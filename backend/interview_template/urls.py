from rest_framework.routers import DefaultRouter

from .views import InterviewTemplateViewSet

router = DefaultRouter()
router.register(r"templates", InterviewTemplateViewSet, basename="templates")

urlpatterns = router.urls

