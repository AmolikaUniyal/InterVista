from rest_framework import permissions
from rest_framework.response import Response
from rest_framework.views import APIView

from cohort_analytics.permissions import IsAnalyticsAdminOrOwner
from cohort_analytics.serializers import (
    AdminDashboardSerializer,
    CandidateDashboardSerializer,
    CompletionMetricsSerializer,
    DomainAnalyticsSerializer,
    PerformanceTrendSerializer,
    SkillAnalyticsSerializer,
)
from cohort_analytics.services import AnalyticsService


class CandidateDashboardView(APIView):
    permission_classes = (permissions.IsAuthenticated, IsAnalyticsAdminOrOwner)

    def get(self, request):
        data = AnalyticsService().get_candidate_dashboard(request.user, request.query_params)
        return Response(CandidateDashboardSerializer(data).data)


class AdminDashboardView(APIView):
    permission_classes = (permissions.IsAuthenticated, IsAnalyticsAdminOrOwner)

    def get(self, request):
        if request.user.role != "admin":
            data = AnalyticsService().get_candidate_dashboard(request.user, request.query_params)
            return Response(CandidateDashboardSerializer(data).data)
        data = AnalyticsService().get_admin_dashboard(request.query_params)
        return Response(AdminDashboardSerializer(data).data)


class PerformanceTrendsView(APIView):
    permission_classes = (permissions.IsAuthenticated, IsAnalyticsAdminOrOwner)

    def get(self, request):
        data = AnalyticsService().get_performance_trends(request.query_params)
        return Response(PerformanceTrendSerializer(data).data)


class DomainPerformanceView(APIView):
    permission_classes = (permissions.IsAuthenticated, IsAnalyticsAdminOrOwner)

    def get(self, request):
        data = AnalyticsService().get_domain_performance(request.query_params)
        return Response(DomainAnalyticsSerializer(data).data)


class SkillBreakdownView(APIView):
    permission_classes = (permissions.IsAuthenticated, IsAnalyticsAdminOrOwner)

    def get(self, request):
        data = AnalyticsService().get_skill_breakdown(request.query_params)
        return Response(SkillAnalyticsSerializer(data).data)


class PracticeProgressView(APIView):
    permission_classes = (permissions.IsAuthenticated, IsAnalyticsAdminOrOwner)

    def get(self, request):
        data = AnalyticsService().get_completion_metrics(request.query_params)
        return Response(CompletionMetricsSerializer(data).data)

