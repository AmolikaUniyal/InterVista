from django.shortcuts import get_object_or_404
from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView

from authentication.permissions import IsAdminRole
from interview_session.models import InterviewSession

from .models import Evaluation, Rubric
from .permissions import IsEvaluationOwnerOrAdmin
from .serializers import EvaluationRunSerializer, EvaluationSerializer, RubricSerializer
from .services import EvaluationService


class EvaluationViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = EvaluationSerializer
    permission_classes = (permissions.IsAuthenticated, IsEvaluationOwnerOrAdmin)

    def get_queryset(self):
        user = self.request.user
        queryset = Evaluation.objects.select_related("interview_session", "rubric").order_by("-created_at")
        if user.role != "admin":
            queryset = queryset.filter(interview_session__candidate=user)
        return queryset

    @action(detail=False, methods=["post"], url_path="run")
    def run(self, request):
        serializer = EvaluationRunSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        session = get_object_or_404(InterviewSession, id=serializer.validated_data["interview_session"])
        rubric = get_object_or_404(Rubric, id=serializer.validated_data["rubric"])
        if request.user.role != "admin" and session.candidate_id != request.user.id:
            return Response({"code": "forbidden_evaluation", "message": "You do not have access to this session."}, status=status.HTTP_403_FORBIDDEN)
        evaluation = EvaluationService().generate_evaluation(session, rubric)
        return Response(EvaluationSerializer(evaluation).data, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=["get"], url_path="session/(?P<session_id>[^/.]+)")
    def by_session(self, request, session_id=None):
        evaluation = get_object_or_404(Evaluation, interview_session_id=session_id)
        self.check_object_permissions(request, evaluation)
        return Response(EvaluationSerializer(evaluation).data)


class RubricViewSet(viewsets.ModelViewSet):
    serializer_class = RubricSerializer
    permission_classes = (permissions.IsAuthenticated, IsAdminRole)
    queryset = Rubric.objects.all().order_by("-created_at")


class FeedbackSerializerMixin:
    pass

