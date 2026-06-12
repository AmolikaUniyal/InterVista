import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse

from evaluation.models import Evaluation, Rubric
from feedback_report.models import FeedbackReport
from feedback_report.services import FeedbackReportService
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


@pytest.fixture
def evaluation(completed_session, rubric):
    return Evaluation.objects.create(
        interview_session=completed_session,
        rubric=rubric,
        communication_score=80,
        technical_score=85,
        confidence_score=78,
        problem_solving_score=82,
        overall_score=81.25,
        ai_summary="Summary",
        strengths=["Strong technical performance"],
        weaknesses=["Confidence can be stronger"],
        recommendations=[],
    )


def test_generate_report_service(evaluation):
    report = FeedbackReportService().generate_report(evaluation)
    assert report.evaluation == evaluation
    assert report.generated_report


def test_candidate_can_view_feedback(api_client, candidate_user, evaluation):
    report = FeedbackReportService().generate_report(evaluation)
    api_client.force_authenticate(user=candidate_user)
    response = api_client.get(reverse("feedback-detail", kwargs={"session_id": evaluation.interview_session.id}))
    assert response.status_code == 200
    assert response.data["id"] == str(report.id)


def test_candidate_can_download_feedback(api_client, candidate_user, evaluation):
    report = FeedbackReportService().generate_report(evaluation)
    api_client.force_authenticate(user=candidate_user)
    response = api_client.get(reverse("feedback-download", kwargs={"pk": report.id}))
    assert response.status_code == 200
    assert response.content

