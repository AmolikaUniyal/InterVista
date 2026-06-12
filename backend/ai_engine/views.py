from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from drf_spectacular.utils import OpenApiResponse, extend_schema

from .serializers import (
    EvaluateResponseSerializer,
    EvaluateSessionSerializer,
    GenerateFeedbackSerializer,
    GeneratePracticePlanSerializer,
    GenerateQuestionsSerializer,
)
from .services import (
    EvaluationService,
    FeedbackGenerationService,
    PracticeRecommendationService,
    QuestionGenerationService,
)
from .throttles import AIRequestThrottle
from .tasks import generate_feedback as generate_feedback_task, run_ai_evaluation


class GenerateQuestionsView(APIView):
    permission_classes = (permissions.IsAuthenticated,)
    throttle_classes = (AIRequestThrottle,)

    @extend_schema(tags=["AI Engine"], responses={200: OpenApiResponse(description="Question generation result")})
    def post(self, request):
        serializer = GenerateQuestionsSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(QuestionGenerationService().generate_questions(**serializer.validated_data), status=status.HTTP_200_OK)


class EvaluateResponseView(APIView):
    permission_classes = (permissions.IsAuthenticated,)
    throttle_classes = (AIRequestThrottle,)

    @extend_schema(tags=["AI Engine"], responses={200: OpenApiResponse(description="Response evaluation result")})
    def post(self, request):
        serializer = EvaluateResponseSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(EvaluationService().evaluate_response(**serializer.validated_data), status=status.HTTP_200_OK)


class EvaluateSessionView(APIView):
    permission_classes = (permissions.IsAuthenticated,)
    throttle_classes = (AIRequestThrottle,)

    @extend_schema(tags=["AI Engine"], responses={200: OpenApiResponse(description="Session evaluation result")})
    def post(self, request):
        serializer = EvaluateSessionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        task = run_ai_evaluation.delay(str(serializer.validated_data["session_id"]))
        return Response({"task_id": task.id, "status": "queued"}, status=status.HTTP_202_ACCEPTED)


class GenerateFeedbackView(APIView):
    permission_classes = (permissions.IsAuthenticated,)
    throttle_classes = (AIRequestThrottle,)

    @extend_schema(tags=["AI Engine"], responses={200: OpenApiResponse(description="Feedback generation result")})
    def post(self, request):
        serializer = GenerateFeedbackSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        task = generate_feedback_task.delay(str(serializer.validated_data["session_id"]))
        return Response({"task_id": task.id, "status": "queued"}, status=status.HTTP_202_ACCEPTED)


class GeneratePracticePlanView(APIView):
    permission_classes = (permissions.IsAuthenticated,)
    throttle_classes = (AIRequestThrottle,)

    @extend_schema(tags=["AI Engine"], responses={200: OpenApiResponse(description="Practice plan generation result")})
    def post(self, request):
        serializer = GeneratePracticePlanSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(PracticeRecommendationService().generate_practice_tasks(**serializer.validated_data), status=status.HTTP_200_OK)
