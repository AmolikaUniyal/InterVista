from django.urls import path

from .views import FeedbackReportDetailView, FeedbackReportDownloadView

urlpatterns = [
    path("feedback/<uuid:session_id>/", FeedbackReportDetailView.as_view(), name="feedback-detail"),
    path("feedback/<uuid:pk>/download/", FeedbackReportDownloadView.as_view(), name="feedback-download"),
]

