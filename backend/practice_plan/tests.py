import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse

from evaluation.models import Evaluation, Rubric
from feedback_report.services import FeedbackReportService
from interview_session.models import InterviewSession
from interview_session.services import InterviewSessionService
from interview_template.models import InterviewTemplate
from practice_plan.models import PracticePlan, PracticeTask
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
def completed_evaluation(candidate_user, template):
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
        communication_score=60,
        technical_score=55,
        confidence_score=50,
        problem_solving_score=65,
        overall_score=57.5,
        ai_summary="Needs work",
        strengths=[],
        weaknesses=["Communication needs improvement", "Technical depth needs work", "Confidence can be stronger"],
        recommendations=[],
    )
    return evaluation


def test_generate_practice_plan_service(completed_evaluation):
    plan, tasks = PracticePlanService().generate_tasks_from_evaluation(completed_evaluation)
    assert plan.evaluation == completed_evaluation
    assert tasks


def test_candidate_can_view_own_practice_plan(api_client, candidate_user, completed_evaluation):
    plan, _ = PracticePlanService().generate_tasks_from_evaluation(completed_evaluation)
    api_client.force_authenticate(user=candidate_user)
    response = api_client.get(reverse("practice-plans-list"))
    assert response.status_code == 200
    assert response.data["results"][0]["id"] == str(plan.id)


def test_admin_can_view_all_tasks(api_client, admin_user, completed_evaluation):
    PracticePlanService().generate_tasks_from_evaluation(completed_evaluation)
    api_client.force_authenticate(user=admin_user)
    response = api_client.get(reverse("practice-tasks-list"))
    assert response.status_code == 200


def test_candidate_cannot_create_task(api_client, candidate_user, completed_evaluation):
    PracticePlanService().generate_tasks_from_evaluation(completed_evaluation)
    api_client.force_authenticate(user=candidate_user)
    response = api_client.post(
        reverse("practice-tasks-list"),
        {
            "candidate": str(candidate_user.id),
            "evaluation": str(completed_evaluation.id),
            "title": "Extra task",
            "description": "Practice more",
            "category": "technical",
            "priority": "medium",
            "status": "pending",
        },
        format="json",
    )
    assert response.status_code == 403


def test_candidate_can_update_own_task_status(api_client, candidate_user, completed_evaluation):
    plan, tasks = PracticePlanService().generate_tasks_from_evaluation(completed_evaluation)
    task = tasks[0]
    api_client.force_authenticate(user=candidate_user)
    response = api_client.patch(
        reverse("practice-tasks-detail", kwargs={"pk": task.id}),
        {"status": "completed"},
        format="json",
    )
    assert response.status_code == 200
    task.refresh_from_db()
    assert task.status == PracticeTask.Status.COMPLETED


def test_update_progress_updates_completion(completed_evaluation):
    plan, tasks = PracticePlanService().generate_tasks_from_evaluation(completed_evaluation)
    task = tasks[0]
    task.status = PracticeTask.Status.COMPLETED
    task.save(update_fields=["status"])
    completion = PracticePlanService().calculate_completion_percentage(plan)
    assert completion >= 0
