from rest_framework.routers import DefaultRouter

from .views import JobRecommendationViewSet, JobViewSet

router = DefaultRouter()
router.register(r"jobs", JobViewSet, basename="jobs")
router.register(r"job-recommendations", JobRecommendationViewSet, basename="job-recommendations")

urlpatterns = router.urls
