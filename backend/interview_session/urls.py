from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import InterviewSessionViewSet, ResponseSubmissionView, SessionResponsesView

router = DefaultRouter()
router.register(r"interviews", InterviewSessionViewSet, basename="interviews")

urlpatterns = router.urls + [
    path("interviews/<uuid:pk>/submit-response/", ResponseSubmissionView.as_view(), name="submit-response"),
    path("interviews/<uuid:pk>/responses/", SessionResponsesView.as_view(), name="session-responses"),
]

