import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse

from interview_session.models import InterviewSession
from interview_session.services import InterviewSessionService
from interview_template.models import InterviewTemplate
from question_bank.models import Question


pytestmark = pytest.mark.django_db


@pytest.fixture
def candidate_user():
    return get_user_model().objects.create_user(
        email="candidate@example.com",
        username="candidate",
        password="StrongPass123!",
    )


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


@pytest.fixture
def question(template):
    return Question.objects.create(
        interview_template=template,
        question_text="Explain Django ORM.",
        question_type="technical",
        difficulty="easy",
        expected_answer="ORM abstraction.",
        tags=[],
        is_active=True,
    )


def test_start_session_service(candidate_user, template):
    session = InterviewSessionService.start_session(candidate=candidate_user, template=template)
    assert session.status == InterviewSession.Status.ACTIVE
    assert session.started_at is not None


def test_candidate_can_start_session(api_client, candidate_user, template):
    api_client.force_authenticate(user=candidate_user)
    response = api_client.post(reverse("interviews-start"), {"template": str(template.id)}, format="json")
    assert response.status_code == 201
    assert InterviewSession.objects.filter(candidate=candidate_user, template=template).exists()


def test_candidate_can_only_see_own_sessions(api_client, candidate_user, admin_user, template):
    own_session = InterviewSessionService.start_session(candidate=candidate_user, template=template)
    other_user = get_user_model().objects.create_user(
        email="other@example.com",
        username="other",
        password="StrongPass123!",
    )
    InterviewSessionService.start_session(candidate=other_user, template=template)

    api_client.force_authenticate(user=candidate_user)
    response = api_client.get(reverse("interviews-list"))
    assert response.status_code == 200
    assert len(response.data["results"]) == 1
    assert response.data["results"][0]["id"] == str(own_session.id)


def test_admin_can_view_all_sessions(api_client, admin_user, candidate_user, template):
    InterviewSessionService.start_session(candidate=candidate_user, template=template)
    api_client.force_authenticate(user=admin_user)
    response = api_client.get(reverse("interviews-list"))
    assert response.status_code == 200
    assert len(response.data["results"]) == 1


def test_complete_session_sets_ended_at_and_duration(candidate_user, template):
    session = InterviewSessionService.start_session(candidate=candidate_user, template=template)
    session.started_at = session.started_at - __import__("datetime").timedelta(minutes=15)
    session.save(update_fields=["started_at"])
    session = InterviewSessionService.complete_session(session, overall_score=88.5)
    assert session.status == InterviewSession.Status.COMPLETED
    assert session.ended_at is not None
    assert session.duration == 15

