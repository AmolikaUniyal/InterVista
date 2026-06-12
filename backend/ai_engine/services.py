from pathlib import Path

from integrations.ai_factory import AIProviderFactory


class PromptLoader:
    base_dir = Path(__file__).resolve().parent / "prompts"

    @classmethod
    def load(cls, filename):
        return (cls.base_dir / filename).read_text(encoding="utf-8")


class QuestionGenerationService:
    def __init__(self, provider=None):
        self.provider = provider or AIProviderFactory.get_provider()

    def generate_questions(self, *, role, domain, difficulty, number_of_questions):
        return self.provider.generate_questions(
            prompt=PromptLoader.load("question_generation.txt"),
            role=role,
            domain=domain,
            difficulty=difficulty,
            number_of_questions=number_of_questions,
        )


class EvaluationService:
    def __init__(self, provider=None):
        self.provider = provider or AIProviderFactory.get_provider()

    def evaluate_response(self, *, question, answer):
        return self.provider.evaluate_response(
            prompt=PromptLoader.load("evaluation.txt"),
            question=question,
            answer=answer,
        )

    def evaluate_session(self, *, session_id):
        return self.provider.evaluate_session(
            prompt=PromptLoader.load("evaluation.txt"),
            session_id=session_id,
        )


class FeedbackGenerationService:
    def __init__(self, provider=None):
        self.provider = provider or AIProviderFactory.get_provider()

    def generate_feedback_report(self, *, session_id):
        return self.provider.generate_feedback(
            prompt=PromptLoader.load("feedback.txt"),
            session_id=session_id,
        )


class PracticeRecommendationService:
    def __init__(self, provider=None):
        self.provider = provider or AIProviderFactory.get_provider()

    def generate_practice_tasks(self, *, evaluation_id):
        return self.provider.generate_practice_plan(
            prompt=PromptLoader.load("practice_plan.txt"),
            evaluation_id=evaluation_id,
        )


class ResumeAnalysisService:
    def __init__(self, provider=None):
        self.provider = provider or AIProviderFactory.get_provider()

    def analyze_resume(self, *, resume_text, filename):
        return self.provider.summarize_resume(
            prompt=PromptLoader.load("resume_analysis.txt"),
            resume_text=resume_text,
            filename=filename,
        )

    def extract_skills(self, *, resume_text):
        return self.provider.summarize_resume(
            prompt=PromptLoader.load("resume_analysis.txt"),
            resume_text=resume_text,
        )

    def calculate_ats_score(self, *, resume_text):
        result = self.provider.summarize_resume(
            prompt=PromptLoader.load("resume_analysis.txt"),
            resume_text=resume_text,
        )
        return result.get("ats_score", 78.5) if isinstance(result, dict) else 78.5

    def generate_improvements(self, *, resume_text):
        result = self.provider.summarize_resume(
            prompt=PromptLoader.load("resume_analysis.txt"),
            resume_text=resume_text,
        )
        return result.get("improvement_suggestions", ["Tailor the resume to the role"]) if isinstance(result, dict) else ["Tailor the resume to the role"]
