from rest_framework import filters, permissions, status, viewsets
from rest_framework.response import Response

from authentication.permissions import IsAdminRole

from .models import Question
from .serializers import QuestionSerializer
from .services import QuestionService


class QuestionViewSet(viewsets.ModelViewSet):
    serializer_class = QuestionSerializer
    permission_classes = (permissions.IsAuthenticated,)
    filter_backends = (filters.SearchFilter, filters.OrderingFilter)
    search_fields = ("question_text",)
    ordering_fields = ("created_at", "difficulty", "question_type")

    def get_queryset(self):
        queryset = Question.objects.select_related("interview_template").all().order_by("-created_at")
        params = self.request.query_params
        difficulty = params.get("difficulty")
        question_type = params.get("question_type")
        domain = params.get("domain")

        if difficulty:
            queryset = queryset.filter(difficulty=difficulty)
        if question_type:
            queryset = queryset.filter(question_type=question_type)
        if domain:
            queryset = queryset.filter(interview_template__domain__iexact=domain)
        return queryset

    def get_permissions(self):
        if self.action in {"create", "update", "partial_update", "destroy"}:
            return [permissions.IsAuthenticated(), IsAdminRole()]
        return [permissions.IsAuthenticated()]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        question = QuestionService.create_question(serializer.validated_data)
        output = self.get_serializer(question)
        return Response(output.data, status=status.HTTP_201_CREATED)

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop("partial", False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        question = QuestionService.update_question(instance, serializer.validated_data)
        output = self.get_serializer(question)
        return Response(output.data)
