import pytest
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse

from evaluation.models import Evaluation, Rubric
from interview_session.models import InterviewSession
from interview_session.services import InterviewSessionService
from interview_template.models import InterviewTemplate
from jobs.models import Job, JobRecommendation
from jobs.services import JobRecommendationService
from practice_plan.services import PracticePlanService
from resume_analysis.models import Resume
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
def admin_user():
    return get_user_model().objects.create_superuser(
        email="admin@example.com",
        username="admin",
        password="StrongPass123!",
    )


@pytest.fixture
def pdf_file():
    return SimpleUploadedFile("resume.pdf", b"%PDF-1.4 test resume", content_type="application/pdf")


@pytest.fixture
def resume(candidate_user, pdf_file):
    return ResumeService.upload_resume(candidate=candidate_user, file_obj=pdf_file)


@pytest.fixture
def template(candidate_user):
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
        strengths=["Clear communication"],
        weaknesses=["Confidence can be stronger"],
        recommendations=["Practice mock interviews"],
    )
    PracticePlanService().generate_tasks_from_evaluation(evaluation)
    return evaluation


@pytest.fixture
def job():
    return Job.objects.create(
        title="Backend Engineer",
        company="Acme",
        location="Remote",
        employment_type="Full-time",
        experience_required="2-4 years",
        skills_required=["Python", "Django", "REST"],
        description="Build backend systems.",
        application_url="https://example.com/apply",
        is_active=True,
    )


def test_resume_upload_and_analysis(api_client, candidate_user, pdf_file):
    api_client.force_authenticate(user=candidate_user)
    response = api_client.post(reverse("resume-upload"), {"file": pdf_file}, format="multipart")
    assert response.status_code == 201
    assert "analysis" in response.data


def test_resume_analysis_endpoint(api_client, candidate_user, resume):
    api_client.force_authenticate(user=candidate_user)
    response = api_client.get(reverse("resumes-analysis", kwargs={"pk": resume.id}))
    assert response.status_code == 200


def test_job_recommendation_service(candidate_user, resume, evaluation, job):
    recommendation = JobRecommendationService().recommend_jobs(candidate=candidate_user)[0]
    assert recommendation.match_score >= 0


def test_candidate_can_view_recommended_jobs(api_client, candidate_user, job, resume, evaluation):
    api_client.force_authenticate(user=candidate_user)
    response = api_client.get(reverse("jobs-recommended"))
    assert response.status_code == 200


def test_admin_can_manage_jobs(api_client, admin_user):
    api_client.force_authenticate(user=admin_user)
    response = api_client.post(
        reverse("jobs-list"),
        {
            "title": "Platform Engineer",
            "company": "Acme",
            "location": "Remote",
            "employment_type": "Full-time",
            "experience_required": "3+ years",
            "skills_required": ["Python"],
            "description": "Build systems.",
            "application_url": "https://example.com/apply",
            "is_active": True,
        },
        format="json",
    )
    assert response.status_code in (200, 201)

