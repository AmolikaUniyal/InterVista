import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse

from evaluation.models import Evaluation, Rubric
from feedback_report.models import FeedbackReport
from interview_session.models import InterviewSession
from interview_session.services import InterviewSessionService
from interview_template.models import InterviewTemplate
from practice_plan.services import PracticePlanService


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
def evaluation(candidate_user, template):
    session = InterviewSessionService.start_session(candidate=candidate_user, template=template)
    session.status = InterviewSession.Status.COMPLETED
    session.save(update_fields=["status"])
    rubric = Rubric.objects.create(
        name="Default",
        description="Default rubric",
        communication_weight=25,
        technical_weight=35,
        confidence_weight=20,
        problem_solving_weight=20,
    )
    evaluation = Evaluation.objects.create(
        interview_session=session,
        rubric=rubric,
        communication_score=80,
        technical_score=85,
        confidence_score=78,
        problem_solving_score=82,
        overall_score=81.25,
        ai_summary="Summary",
        strengths=["Strong technical performance", "Clear communication"],
        weaknesses=["Confidence can be stronger"],
        recommendations=["Practice mock interviews"],
    )
    FeedbackReport.objects.create(
        interview_session=session,
        evaluation=evaluation,
        generated_report="Report",
        strengths=evaluation.strengths,
        weaknesses=evaluation.weaknesses,
        recommendations=evaluation.recommendations,
    )
    PracticePlanService().generate_tasks_from_evaluation(evaluation)
    return evaluation


def test_candidate_dashboard(api_client, candidate_user, evaluation):
    api_client.force_authenticate(user=candidate_user)
    response = api_client.get(reverse("analytics-dashboard"))
    assert response.status_code == 200
    assert "total_interviews" in response.data


def test_candidate_dashboard_alias_matches_frontend_contract(api_client, candidate_user, evaluation):
    api_client.force_authenticate(user=candidate_user)
    response = api_client.get(reverse("candidate-dashboard"))

    assert response.status_code == 200
    assert set(response.data) == {
        "total_interviews",
        "completed_interviews",
        "average_score",
        "improvement_score",
        "recent_sessions",
    }
    assert response.data["recent_sessions"]
    assert response.data["recent_sessions"][0]["domain"] == "software"


def test_admin_dashboard(api_client, admin_user, evaluation):
    api_client.force_authenticate(user=admin_user)
    response = api_client.get(reverse("analytics-performance"))
    assert response.status_code == 200
    assert "total_candidates" in response.data


def test_candidate_cannot_access_other_dashboard(api_client, evaluation):
    other = get_user_model().objects.create_user(
        email="other@example.com",
        username="other",
        password="StrongPass123!",
    )
    api_client.force_authenticate(user=other)
    response = api_client.get(reverse("analytics-performance"))
    assert response.status_code == 200
    assert "total_interviews" in response.data


def test_trends_endpoint(api_client, admin_user, evaluation):
    api_client.force_authenticate(user=admin_user)
    response = api_client.get(reverse("analytics-trends"))
    assert response.status_code == 200
