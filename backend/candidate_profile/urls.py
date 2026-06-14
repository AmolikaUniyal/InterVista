from django.urls import path

from .views import CandidateProfileView, ResumeUploadView

app_name = "candidate_profile"

urlpatterns = [
    path("", CandidateProfileView.as_view(), name="profile"),
    path("resume/", ResumeUploadView.as_view(), name="resume"),
    path("upload-resume/", ResumeUploadView.as_view(), name="upload-resume"),
]
