class AIService:
    def __init__(self, provider=None):
        from .ai_factory import AIProviderFactory

        self.provider = provider or AIProviderFactory.get_provider()

    def evaluate_response(self, session, responses, rubric):
        return self.provider.evaluate_response(session=session, responses=responses, rubric=rubric)

    def generate_feedback(self, evaluation):
        return self.provider.generate_feedback(evaluation=evaluation)

    def summarize_session(self, session):
        result = self.provider.evaluate_session(session=session)
        if isinstance(result, dict):
            return result.get("ai_summary") or result.get("feedback") or result.get("summary") or str(result)
        return result
