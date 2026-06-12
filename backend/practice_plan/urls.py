from rest_framework.routers import DefaultRouter

from .views import PracticePlanViewSet, PracticeTaskViewSet

router = DefaultRouter()
router.register(r"practice-plans", PracticePlanViewSet, basename="practice-plans")
router.register(r"practice-tasks", PracticeTaskViewSet, basename="practice-tasks")

urlpatterns = router.urls

