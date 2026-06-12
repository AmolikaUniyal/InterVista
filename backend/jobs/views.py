from django.shortcuts import get_object_or_404
from rest_framework import filters, permissions, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema, extend_schema_view

from authentication.permissions import IsAdminRole
from candidate_profile.models import CandidateProfile

from .models import Job, JobRecommendation
from .permissions import IsAdminOrReadOnly, IsJobRecommendationOwnerOrAdmin
from .serializers import JobRecommendationSerializer, JobSerializer
from .services import JobRecommendationService
from .tasks import generate_job_recommendations


@extend_schema_view(
    list=extend_schema(tags=["Jobs"], responses={200: JobSerializer}),
    retrieve=extend_schema(tags=["Jobs"], responses={200: JobSerializer}),
    create=extend_schema(tags=["Jobs"], request=JobSerializer, responses={201: JobSerializer}),
    update=extend_schema(tags=["Jobs"], request=JobSerializer, responses={200: JobSerializer}),
    partial_update=extend_schema(tags=["Jobs"], request=JobSerializer, responses={200: JobSerializer}),
    recommended=extend_schema(tags=["Jobs"], responses={200: JobRecommendationSerializer}),
    recommended_for_candidate=extend_schema(tags=["Jobs"], responses={200: JobRecommendationSerializer}),
)
class JobViewSet(viewsets.ModelViewSet):
    serializer_class = JobSerializer
    permission_classes = (permissions.IsAuthenticated, IsAdminOrReadOnly)
    filter_backends = (filters.SearchFilter,)
    search_fields = ("title", "company", "location", "employment_type", "skills_required", "description")

    def get_queryset(self):
        queryset = Job.objects.filter(is_active=True).order_by("-created_at")
        location = self.request.query_params.get("location")
        skill = self.request.query_params.get("skills")
        experience = self.request.query_params.get("experience")
        employment_type = self.request.query_params.get("employment_type")
        if location:
            queryset = queryset.filter(location__icontains=location)
        if skill:
            queryset = queryset.filter(skills_required__contains=[skill])
        if experience:
            queryset = queryset.filter(experience_required__icontains=experience)
        if employment_type:
            queryset = queryset.filter(employment_type__iexact=employment_type)
        return queryset

    @action(detail=False, methods=["get"], url_path="recommended")
    def recommended(self, request):
        task = generate_job_recommendations.delay(str(request.user.id))
        return Response({"task_id": task.id, "status": "queued"}, status=202)

    @action(detail=False, methods=["get"], url_path="recommended/(?P<candidate_id>[^/.]+)")
    def recommended_for_candidate(self, request, candidate_id=None):
        if request.user.role != "admin" and str(request.user.id) != candidate_id:
            return Response({"code": "forbidden_job_recommendation", "message": "You do not have access to these recommendations."}, status=403)
        queryset = JobRecommendation.objects.filter(candidate_id=candidate_id).select_related("job").order_by("-match_score")
        return Response(JobRecommendationSerializer(queryset, many=True).data)


class JobRecommendationViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = JobRecommendationSerializer
    permission_classes = (permissions.IsAuthenticated, IsJobRecommendationOwnerOrAdmin)

    def get_queryset(self):
        queryset = JobRecommendation.objects.select_related("job", "candidate").order_by("-match_score")
        if self.request.user.role != "admin":
            queryset = queryset.filter(candidate=self.request.user)
        return queryset
