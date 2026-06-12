import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse

from interview_template.models import InterviewTemplate


pytestmark = pytest.mark.django_db


@pytest.fixture
def admin_user():
    return get_user_model().objects.create_superuser(
        email="admin@example.com",
        username="admin",
        password="StrongPass123!",
    )


def test_authenticated_user_can_list_templates(api_client, admin_user):
    template = InterviewTemplate.objects.create(
        title="Backend Interview",
        description="Backend focus",
        domain="software",
        difficulty="medium",
        duration=45,
        interview_type="mock",
        is_active=True,
    )
    api_client.force_authenticate(user=admin_user)

    response = api_client.get(reverse("templates-list"))

    assert response.status_code == 200
    assert response.data["results"][0]["id"] == str(template.id)


def test_admin_can_create_template(api_client, admin_user):
    api_client.force_authenticate(user=admin_user)

    response = api_client.post(
        reverse("templates-list"),
        {
            "title": "Frontend Interview",
            "description": "Frontend focus",
            "domain": "software",
            "difficulty": "easy",
            "duration": 30,
            "interview_type": "mock",
            "is_active": True,
        },
        format="json",
    )

    assert response.status_code == 201
    assert InterviewTemplate.objects.filter(title="Frontend Interview").exists()


def test_non_admin_cannot_create_template(api_client):
    user = get_user_model().objects.create_user(
        email="user@example.com",
        username="user",
        password="StrongPass123!",
    )
    api_client.force_authenticate(user=user)

    response = api_client.post(
        reverse("templates-list"),
        {
            "title": "Frontend Interview",
            "description": "Frontend focus",
            "domain": "software",
            "difficulty": "easy",
            "duration": 30,
            "interview_type": "mock",
            "is_active": True,
        },
        format="json",
    )

    assert response.status_code == 403


def test_filter_templates_by_domain(api_client, admin_user):
    InterviewTemplate.objects.create(
        title="Data Interview",
        description="Data focus",
        domain="data",
        difficulty="medium",
        duration=60,
        interview_type="mock",
        is_active=True,
    )
    api_client.force_authenticate(user=admin_user)

    response = api_client.get(reverse("templates-list"), {"domain": "data"})

    assert response.status_code == 200
    assert len(response.data["results"]) == 1
