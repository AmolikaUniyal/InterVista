import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse

from interview_template.models import InterviewTemplate
from question_bank.models import Question


pytestmark = pytest.mark.django_db


@pytest.fixture
def admin_user():
    return get_user_model().objects.create_superuser(
        email="admin@example.com",
        username="admin",
        password="StrongPass123!",
    )


@pytest.fixture
def template():
    return InterviewTemplate.objects.create(
        title="Backend Interview",
        description="Backend focus",
        domain="software",
        difficulty="medium",
        duration=45,
        interview_type="mock",
        is_active=True,
    )


def test_auth_user_can_list_questions(api_client, admin_user, template):
    question = Question.objects.create(
        interview_template=template,
        question_text="What is Django ORM?",
        question_type="technical",
        difficulty="easy",
        expected_answer="An abstraction layer.",
        tags=["django", "orm"],
        is_active=True,
    )
    api_client.force_authenticate(user=admin_user)

    response = api_client.get(reverse("questions-list"))

    assert response.status_code == 200
    assert response.data["results"][0]["id"] == str(question.id)


def test_admin_can_create_question(api_client, admin_user, template):
    api_client.force_authenticate(user=admin_user)

    response = api_client.post(
        reverse("questions-list"),
        {
            "interview_template": str(template.id),
            "question_text": "Explain REST.",
            "question_type": "technical",
            "difficulty": "medium",
            "expected_answer": "Representational State Transfer.",
            "tags": ["api"],
            "is_active": True,
        },
        format="json",
    )

    assert response.status_code == 201
    assert Question.objects.filter(question_text="Explain REST.").exists()


def test_non_admin_cannot_create_question(api_client, template):
    user = get_user_model().objects.create_user(
        email="user@example.com",
        username="user",
        password="StrongPass123!",
    )
    api_client.force_authenticate(user=user)

    response = api_client.post(
        reverse("questions-list"),
        {
            "interview_template": str(template.id),
            "question_text": "Explain REST.",
            "question_type": "technical",
            "difficulty": "medium",
            "expected_answer": "Representational State Transfer.",
            "tags": ["api"],
            "is_active": True,
        },
        format="json",
    )

    assert response.status_code == 403


def test_filter_questions_by_difficulty(api_client, admin_user, template):
    Question.objects.create(
        interview_template=template,
        question_text="Hard question",
        question_type="technical",
        difficulty="hard",
        expected_answer="Answer",
        tags=[],
        is_active=True,
    )
    api_client.force_authenticate(user=admin_user)

    response = api_client.get(reverse("questions-list"), {"difficulty": "hard"})

    assert response.status_code == 200
    assert len(response.data["results"]) == 1
