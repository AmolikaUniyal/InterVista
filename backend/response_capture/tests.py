import pytest
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse

from interview_session.models import InterviewSession
from interview_session.services import InterviewSessionService
from interview_template.models import InterviewTemplate
from question_bank.models import Question
from response_capture.models import Response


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


@pytest.fixture
def session(candidate_user, template):
    return InterviewSessionService.start_session(candidate=candidate_user, template=template)


def test_save_response_service(session, question):
    response = Response.objects.create(
        interview_session=session,
        question=question,
        answer_text="It is ORM abstraction.",
        transcript="It is ORM abstraction.",
        response_time=42,
    )
    assert response.interview_session == session


def test_candidate_can_submit_response(api_client, candidate_user, session, question):
    api_client.force_authenticate(user=candidate_user)
    response = api_client.post(
        reverse("submit-response", kwargs={"pk": session.id}),
        {
            "question": str(question.id),
            "answer_text": "It is ORM abstraction.",
            "transcript": "It is ORM abstraction.",
            "response_time": 42,
        },
        format="json",
    )
    assert response.status_code == 201
    assert Response.objects.filter(interview_session=session, question=question).exists()


def test_candidate_cannot_submit_for_other_session(api_client, admin_user, session, question):
    other_user = get_user_model().objects.create_user(
        email="other@example.com",
        username="other",
        password="StrongPass123!",
    )
    api_client.force_authenticate(user=other_user)
    response = api_client.post(
        reverse("submit-response", kwargs={"pk": session.id}),
        {
            "question": str(question.id),
            "answer_text": "No access.",
            "transcript": "No access.",
            "response_time": 11,
        },
        format="json",
    )
    assert response.status_code == 403


def test_audio_validation_rejects_large_file(api_client, candidate_user, session, question):
    api_client.force_authenticate(user=candidate_user)
    audio = SimpleUploadedFile("answer.mp3", b"a" * ((25 * 1024 * 1024) + 1), content_type="audio/mpeg")
    response = api_client.post(
        reverse("submit-response", kwargs={"pk": session.id}),
        {
            "question": str(question.id),
            "answer_text": "A",
            "transcript": "A",
            "audio_file": audio,
            "response_time": 5,
        },
        format="multipart",
    )
    assert response.status_code == 400

