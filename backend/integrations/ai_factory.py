from django.conf import settings

from .gemini_provider import GeminiProvider
from .mock_provider import MockProvider
from .openai_provider import OpenAIProvider


class AIProviderFactory:
    @staticmethod
    def get_provider():
        provider = getattr(settings, "AI_PROVIDER", "mock").lower()
        if provider == "gemini":
            return GeminiProvider()
        if provider == "openai":
            return OpenAIProvider()
        return MockProvider()

