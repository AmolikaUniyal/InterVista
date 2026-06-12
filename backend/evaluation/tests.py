import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse

from evaluation.models import Evaluation, Rubric
from interview_session.models import InterviewSession
from interview_session.services import InterviewSessionService
from interview_template.models import InterviewTemplate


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
def completed_session(candidate_user, template):
    session = InterviewSessionService.start_session(candidate=candidate_user, template=template)
    session.status = InterviewSession.Status.COMPLETED
    session.save(update_fields=["status"])
    return session


@pytest.fixture
def rubric():
    return Rubric.objects.create(
        name="Default",
        description="Default rubric",
        communication_weight=25,
        technical_weight=35,
        confidence_weight=20,
        problem_solving_weight=20,
    )


def test_rubric_weights_must_total_100():
    with pytest.raises(Exception):
        Rubric.objects.create(
            name="Bad",
            description="Bad rubric",
            communication_weight=10,
            technical_weight=10,
            confidence_weight=10,
            problem_solving_weight=10,
        )


def test_admin_can_run_evaluation(api_client, admin_user, completed_session, rubric):
    api_client.force_authenticate(user=admin_user)
    response = api_client.post(
        reverse("evaluations-run"),
        {"interview_session": str(completed_session.id), "rubric": str(rubric.id)},
        format="json",
    )
    assert response.status_code == 201
    assert Evaluation.objects.filter(interview_session=completed_session).exists()


def test_candidate_can_view_own_evaluation(api_client, candidate_user, completed_session, rubric):
    evaluation = Evaluation.objects.create(
        interview_session=completed_session,
        rubric=rubric,
        communication_score=80,
        technical_score=85,
        confidence_score=78,
        problem_solving_score=82,
        overall_score=81.25,
        ai_summary="Summary",
        strengths=[],
        weaknesses=[],
        recommendations=[],
    )
    api_client.force_authenticate(user=candidate_user)
    response = api_client.get(reverse("evaluations-detail", kwargs={"pk": evaluation.id}))
    assert response.status_code == 200

