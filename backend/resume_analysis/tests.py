import pytest
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse

from resume_analysis.models import Resume, ResumeAnalysis
from resume_analysis.services import ResumeService


pytestmark = pytest.mark.django_db


@pytest.fixture
def candidate_user():
    return get_user_model().objects.create_user(
        email="candidate@example.com",
        username="candidate",
        password="StrongPass123!",
    )


@pytest.fixture
def pdf_file():
    return SimpleUploadedFile("resume.pdf", b"%PDF-1.4 test", content_type="application/pdf")


@pytest.fixture
def docx_file():
    return SimpleUploadedFile(
        "resume.docx",
        b"PK\x03\x04 test docx content",
        content_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    )


def test_resume_upload_service(candidate_user, pdf_file):
    resume = ResumeService.upload_resume(candidate=candidate_user, file_obj=pdf_file)
    assert resume.candidate == candidate_user


def test_resume_upload_api(api_client, candidate_user, pdf_file):
    api_client.force_authenticate(user=candidate_user)
    response = api_client.post(reverse("resume-upload"), {"file": pdf_file}, format="multipart")
    assert response.status_code == 201
    assert Resume.objects.filter(candidate=candidate_user).exists()


def test_resume_rejects_invalid_extension(api_client, candidate_user):
    api_client.force_authenticate(user=candidate_user)
    bad = SimpleUploadedFile("resume.txt", b"plain text", content_type="text/plain")
    response = api_client.post(reverse("resume-upload"), {"file": bad}, format="multipart")
    assert response.status_code == 400


def test_resume_analysis_created(candidate_user, pdf_file):
    resume = ResumeService.upload_resume(candidate=candidate_user, file_obj=pdf_file)
    analysis = ResumeService.analyze_resume(resume)
    assert analysis.resume == resume

