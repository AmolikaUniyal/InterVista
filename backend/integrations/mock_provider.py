from .base_ai_provider import AIProvider


class MockProvider(AIProvider):
    provider_name = "mock"

    def generate_questions(self, **kwargs):
        count = kwargs.get("number_of_questions", 3)
        return {
            "provider": self.provider_name,
            "questions": [
                {
                    "question_text": f"Mock question {index + 1} for {kwargs.get('role')} in {kwargs.get('domain')}.",
                    "difficulty": kwargs.get("difficulty"),
                }
                for index in range(count)
            ],
        }

    def evaluate_response(self, **kwargs):
        return {
            "provider": self.provider_name,
            "score": 82,
            "feedback": "Mock feedback for the response.",
            "strengths": ["Clear explanation"],
            "weaknesses": ["Could be more concise"],
        }

    def evaluate_session(self, **kwargs):
        return {
            "provider": self.provider_name,
            "ai_summary": "Mock session evaluation summary.",
            "score": 84,
            "feedback": "Mock session evaluation.",
            "strengths": ["Good structure"],
            "weaknesses": ["Needs deeper examples"],
        }

    def generate_feedback(self, **kwargs):
        return {
            "provider": self.provider_name,
            "generated_report": "Mock feedback report generated from the evaluation.",
            "strengths": ["Technical clarity"],
            "weaknesses": ["Confidence"],
            "recommendations": ["Do two timed mocks this week"],
        }

    def generate_practice_plan(self, **kwargs):
        return {
            "provider": self.provider_name,
            "tasks": [
                {"title": "Practice communication", "priority": "medium"},
                {"title": "Review core concepts", "priority": "high"},
            ],
        }

    def summarize_resume(self, **kwargs):
        return {"provider": self.provider_name, "summary": "Mock resume summary."}

    def recommend_jobs(self, **kwargs):
        return {"provider": self.provider_name, "jobs": ["Backend Engineer", "Software Engineer"]}

