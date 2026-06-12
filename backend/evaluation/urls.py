from rest_framework.routers import DefaultRouter

from .views import EvaluationViewSet, RubricViewSet

router = DefaultRouter()
router.register(r"evaluations", EvaluationViewSet, basename="evaluations")
router.register(r"rubrics", RubricViewSet, basename="rubrics")

urlpatterns = router.urls

