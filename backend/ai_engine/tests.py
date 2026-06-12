import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse

from integrations.ai_factory import AIProviderFactory
from ai_engine.services import FeedbackGenerationService, QuestionGenerationService


pytestmark = pytest.mark.django_db


@pytest.fixture
def user():
    return get_user_model().objects.create_user(
        email="candidate@example.com",
        username="candidate",
        password="StrongPass123!",
    )


def test_factory_returns_mock(settings):
    settings.AI_PROVIDER = "mock"
    assert AIProviderFactory.get_provider().__class__.__name__ == "MockProvider"


def test_mock_question_generation(settings):
    settings.AI_PROVIDER = "mock"
    data = QuestionGenerationService().generate_questions(role="Backend Engineer", domain="software", difficulty="medium", number_of_questions=2)
    assert len(data["questions"]) == 2


def test_mock_feedback_generation(settings):
    settings.AI_PROVIDER = "mock"
    data = FeedbackGenerationService().generate_feedback_report(session_id="00000000-0000-0000-0000-000000000000")
    assert "recommendations" in data


def test_api_generate_questions(api_client, user, settings):
    settings.AI_PROVIDER = "mock"
    api_client.force_authenticate(user=user)
    response = api_client.post(
        reverse("ai-generate-questions"),
        {"role": "Backend Engineer", "domain": "software", "difficulty": "medium", "number_of_questions": 2},
        format="json",
    )
    assert response.status_code == 200
    assert "questions" in response.data

