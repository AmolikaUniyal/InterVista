from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView

from authentication.permissions import IsAdminRole
from interview_template.models import InterviewTemplate
from question_bank.models import Question
from question_bank.serializers import QuestionSerializer

from .models import InterviewSession
from .permissions import IsSessionOwnerOrAdmin
from .serializers import (
    InterviewSessionCompleteSerializer,
    InterviewSessionCreateSerializer,
    InterviewSessionDetailSerializer,
    InterviewSessionListSerializer,
    InterviewSessionQuestionsSerializer,
)
from .services import InterviewSessionService


class InterviewSessionViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = (permissions.IsAuthenticated, IsSessionOwnerOrAdmin)

    def get_queryset(self):
        user = self.request.user
        queryset = InterviewSession.objects.select_related("candidate", "template").order_by("-created_at")
        if user.role != "admin":
            queryset = queryset.filter(candidate=user)
        return queryset

    def get_serializer_class(self):
        if self.action == "retrieve":
            return InterviewSessionDetailSerializer
        return InterviewSessionListSerializer

    @action(detail=False, methods=["post"], url_path="start")
    def start(self, request):
        serializer = InterviewSessionCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        template = serializer.validated_data["template"]
        session = InterviewSessionService.start_session(candidate=request.user, template=template)
        return Response(InterviewSessionDetailSerializer(session).data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=["post"], url_path="complete")
    def complete(self, request, pk=None):
        session = self.get_object()
        serializer = InterviewSessionCompleteSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        session = InterviewSessionService.complete_session(session, serializer.validated_data.get("overall_score"))
        return Response(InterviewSessionDetailSerializer(session).data)

    @action(detail=True, methods=["get"], url_path="questions")
    def questions(self, request, pk=None):
        session = self.get_object()
        questions = InterviewSessionService.get_session_questions(session)
        return Response(QuestionSerializer(questions, many=True).data)


class ResponseSubmissionView(APIView):
    permission_classes = (permissions.IsAuthenticated,)

    def post(self, request, pk):
        session = InterviewSession.objects.select_related("candidate", "template").get(pk=pk)
        if request.user.role != "admin" and session.candidate_id != request.user.id:
            return Response(
                {"code": "forbidden_response", "message": "You can only submit responses for your own session."},
                status=status.HTTP_403_FORBIDDEN,
            )
        from response_capture.serializers import ResponseCreateSerializer
        from response_capture.services import ResponseService

        serializer = ResponseCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        response = ResponseService.save_response(session=session, validated_data=serializer.validated_data)
        return Response({"id": str(response.id)}, status=status.HTTP_201_CREATED)


class SessionResponsesView(APIView):
    permission_classes = (permissions.IsAuthenticated,)

    def get(self, request, pk):
        session = InterviewSession.objects.get(pk=pk)
        if request.user.role != "admin" and session.candidate_id != request.user.id:
            return Response(
                {"code": "forbidden_response", "message": "You do not have access to these responses."},
                status=status.HTTP_403_FORBIDDEN,
            )
        from response_capture.models import Response as InterviewResponse
        from response_capture.serializers import ResponseDetailSerializer

        responses = InterviewResponse.objects.select_related("question", "interview_session").filter(interview_session=session)
        return Response(ResponseDetailSerializer(responses, many=True).data)

