from rest_framework import filters, permissions, status, viewsets
from rest_framework.response import Response

from authentication.permissions import IsAdminRole

from .models import InterviewTemplate
from .serializers import InterviewTemplateSerializer
from .services import InterviewTemplateService


class InterviewTemplateViewSet(viewsets.ModelViewSet):
    serializer_class = InterviewTemplateSerializer
    permission_classes = (permissions.IsAuthenticated,)
    filter_backends = (filters.SearchFilter, filters.OrderingFilter)
    search_fields = ("title", "description", "domain", "interview_type")
    ordering_fields = ("created_at", "difficulty", "duration")

    def get_queryset(self):
        queryset = InterviewTemplate.objects.prefetch_related("questions").all().order_by("-created_at")
        domain = self.request.query_params.get("domain")
        difficulty = self.request.query_params.get("difficulty")
        if domain:
            queryset = queryset.filter(domain__iexact=domain)
        if difficulty:
            queryset = queryset.filter(difficulty=difficulty)
        return queryset

    def get_permissions(self):
        if self.action in {"create", "update", "partial_update", "destroy"}:
            return [permissions.IsAuthenticated(), IsAdminRole()]
        return [permissions.IsAuthenticated()]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        template = InterviewTemplateService.create_template(serializer.validated_data)
        output = self.get_serializer(template)
        return Response(output.data, status=status.HTTP_201_CREATED)

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop("partial", False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        template = InterviewTemplateService.update_template(instance, serializer.validated_data)
        output = self.get_serializer(template)
        return Response(output.data)
