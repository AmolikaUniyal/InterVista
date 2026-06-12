from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import ResumeUploadView, ResumeViewSet

router = DefaultRouter()
router.register(r"resumes", ResumeViewSet, basename="resumes")

urlpatterns = [
    path("resumes/upload/", ResumeUploadView.as_view(), name="resume-upload"),
] + router.urls
