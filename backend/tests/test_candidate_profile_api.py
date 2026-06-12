from io import BytesIO

import pytest
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse

from candidate_profile.models import CandidateProfile


pytestmark = pytest.mark.django_db


@pytest.fixture
def user():
    return get_user_model().objects.create_user(
        email="candidate@example.com",
        username="candidate",
        password="StrongPass123!",
    )


def test_candidate_profile_is_created_when_candidate_user_is_created(user):
    assert CandidateProfile.objects.filter(user=user).exists()


def test_profile_requires_authentication(api_client):
    response = api_client.get(reverse("candidate_profile:profile"))

    assert response.status_code == 401


def test_authenticated_user_can_read_profile(api_client, user):
    api_client.force_authenticate(user=user)

    response = api_client.get(reverse("candidate_profile:profile"))

    assert response.status_code == 200
    assert response.data["email"] == user.email
    assert response.data["skills"] == []


def test_authenticated_user_can_update_profile(api_client, user):
    api_client.force_authenticate(user=user)

    response = api_client.put(
        reverse("candidate_profile:profile"),
        {
            "skills": ["Python", "Django"],
            "education": "B.Tech Computer Science",
            "experience": "2 years backend development",
            "target_role": "Backend Engineer",
        },
        format="json",
    )

    assert response.status_code == 200
    assert response.data["skills"] == ["Python", "Django"]
    assert response.data["target_role"] == "Backend Engineer"


def test_resume_upload_accepts_pdf_under_five_mb(api_client, user, settings, tmp_path):
    settings.MEDIA_ROOT = tmp_path
    api_client.force_authenticate(user=user)
    resume = SimpleUploadedFile(
        "resume.pdf",
        b"%PDF-1.4 test resume",
        content_type="application/pdf",
    )

    response = api_client.post(
        reverse("candidate_profile:upload-resume"),
        {"resume": resume},
        format="multipart",
    )

    assert response.status_code == 200
    assert response.data["resume"].endswith(".pdf")


def test_resume_upload_rejects_invalid_extension(api_client, user):
    api_client.force_authenticate(user=user)
    resume = SimpleUploadedFile(
        "resume.txt",
        b"plain text",
        content_type="text/plain",
    )

    response = api_client.post(
        reverse("candidate_profile:upload-resume"),
        {"resume": resume},
        format="multipart",
    )

    assert response.status_code == 400
    assert response.data["resume"]["code"] == "invalid_resume_type"


def test_resume_upload_rejects_files_over_five_mb(api_client, user):
    api_client.force_authenticate(user=user)
    large_file = BytesIO(b"a" * ((5 * 1024 * 1024) + 1))
    resume = SimpleUploadedFile(
        "resume.pdf",
        large_file.read(),
        content_type="application/pdf",
    )

    response = api_client.post(
        reverse("candidate_profile:upload-resume"),
        {"resume": resume},
        format="multipart",
    )

    assert response.status_code == 400
    assert response.data["resume"]["code"] == "resume_too_large"
