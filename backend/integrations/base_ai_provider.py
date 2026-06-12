from abc import ABC, abstractmethod


class AIProvider(ABC):
    provider_name = "base"

    @abstractmethod
    def generate_questions(self, **kwargs):
        raise NotImplementedError

    @abstractmethod
    def evaluate_response(self, **kwargs):
        raise NotImplementedError

    @abstractmethod
    def evaluate_session(self, **kwargs):
        raise NotImplementedError

    @abstractmethod
    def generate_feedback(self, **kwargs):
        raise NotImplementedError

    @abstractmethod
    def generate_practice_plan(self, **kwargs):
        raise NotImplementedError

    @abstractmethod
    def summarize_resume(self, **kwargs):
        raise NotImplementedError

    @abstractmethod
    def recommend_jobs(self, **kwargs):
        raise NotImplementedError

