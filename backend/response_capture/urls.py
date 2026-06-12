from rest_framework.routers import DefaultRouter

from .views import ResponseViewSet

router = DefaultRouter()
router.register(r"responses", ResponseViewSet, basename="responses")

urlpatterns = router.urls

