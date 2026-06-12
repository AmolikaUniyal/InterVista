import os

from .base_ai_provider import AIProvider


class GeminiProvider(AIProvider):
    provider_name = "gemini"

    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")

    def generate_questions(self, **kwargs):
        return {"provider": self.provider_name, "questions": []}

    def evaluate_response(self, **kwargs):
        return {"provider": self.provider_name, "score": 0, "feedback": "", "strengths": [], "weaknesses": []}

    def evaluate_session(self, **kwargs):
        return {"provider": self.provider_name, "ai_summary": "", "score": 0, "feedback": "", "strengths": [], "weaknesses": []}

    def generate_feedback(self, **kwargs):
        return {"provider": self.provider_name, "generated_report": "", "strengths": [], "weaknesses": [], "recommendations": []}

    def generate_practice_plan(self, **kwargs):
        return {"provider": self.provider_name, "tasks": []}

    def summarize_resume(self, **kwargs):
        return {"provider": self.provider_name, "summary": ""}

    def recommend_jobs(self, **kwargs):
        return {"provider": self.provider_name, "jobs": []}

