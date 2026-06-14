from django.urls import path

from .views import (
    AdminDashboardView,
    CandidateDashboardView,
    DomainPerformanceView,
    PerformanceTrendsView,
    PracticeProgressView,
    SkillBreakdownView,
)

urlpatterns = [
    path("dashboard/candidate/", CandidateDashboardView.as_view(), name="candidate-dashboard"),
    path("dashboard/admin/", AdminDashboardView.as_view(), name="dashboard-admin"),
    path("analytics/dashboard/", CandidateDashboardView.as_view(), name="analytics-dashboard"),
    path("analytics/performance/", AdminDashboardView.as_view(), name="analytics-performance"),
    path("analytics/trends/", PerformanceTrendsView.as_view(), name="analytics-trends"),
    path("analytics/domain-performance/", DomainPerformanceView.as_view(), name="analytics-domain-performance"),
    path("analytics/skill-breakdown/", SkillBreakdownView.as_view(), name="analytics-skill-breakdown"),
    path("analytics/practice-progress/", PracticeProgressView.as_view(), name="analytics-practice-progress"),
]
