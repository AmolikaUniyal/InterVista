from django.shortcuts import get_object_or_404
from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from authentication.permissions import IsAdminRole
from evaluation.models import Evaluation

from .models import PracticePlan, PracticeTask
from .permissions import CanUpdateOwnPracticeTask, IsPracticeOwnerOrAdmin
from .serializers import PracticePlanDetailSerializer, PracticePlanSerializer, PracticeTaskSerializer
from .services import PracticePlanService


class PracticePlanViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = (permissions.IsAuthenticated, IsPracticeOwnerOrAdmin)

    def get_queryset(self):
        user = self.request.user
        queryset = PracticePlan.objects.select_related("candidate", "evaluation").prefetch_related("evaluation__practice_tasks").order_by("-created_at")
        if user.role != "admin":
            queryset = queryset.filter(candidate=user)
        return queryset

    def get_serializer_class(self):
        if self.action == "retrieve":
            return PracticePlanDetailSerializer
        return PracticePlanSerializer

    @action(detail=False, methods=["post"], url_path="generate/(?P<evaluation_id>[^/.]+)")
    def generate(self, request, evaluation_id=None):
        evaluation = get_object_or_404(Evaluation, id=evaluation_id)
        if request.user.role != "admin" and evaluation.interview_session.candidate_id != request.user.id:
            return Response(
                {"code": "forbidden_practice_plan", "message": "You do not have access to this evaluation."},
                status=status.HTTP_403_FORBIDDEN,
            )
        plan, tasks = PracticePlanService().generate_tasks_from_evaluation(evaluation)
        serializer = PracticePlanDetailSerializer(plan)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class PracticeTaskViewSet(viewsets.ModelViewSet):
    serializer_class = PracticeTaskSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        user = self.request.user
        queryset = PracticeTask.objects.select_related("candidate", "evaluation").order_by("-created_at")
        status_filter = self.request.query_params.get("status")
        priority_filter = self.request.query_params.get("priority")
        category_filter = self.request.query_params.get("category")
        sort = self.request.query_params.get("sort")

        if user.role != "admin":
            queryset = queryset.filter(candidate=user)
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        if priority_filter:
            queryset = queryset.filter(priority=priority_filter)
        if category_filter:
            queryset = queryset.filter(category__iexact=category_filter)
        if sort == "due_date":
            queryset = queryset.order_by("due_date", "-created_at")
        elif sort == "priority":
            queryset = queryset.order_by("priority", "-created_at")
        elif sort == "created_at":
            queryset = queryset.order_by("-created_at")
        return queryset

    def get_permissions(self):
        if self.action in {"create", "destroy"}:
            return [permissions.IsAuthenticated(), IsAdminRole()]
        if self.action in {"update", "partial_update", "retrieve"}:
            return [permissions.IsAuthenticated(), CanUpdateOwnPracticeTask()]
        return [permissions.IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save()

    def perform_update(self, serializer):
        task = serializer.save()
        PracticePlanService().calculate_completion_percentage(task.evaluation.practice_plan)
