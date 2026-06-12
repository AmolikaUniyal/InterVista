from django.urls import path

from .views import EvaluateResponseView, EvaluateSessionView, GenerateFeedbackView, GeneratePracticePlanView, GenerateQuestionsView

urlpatterns = [
    path("ai/generate-questions/", GenerateQuestionsView.as_view(), name="ai-generate-questions"),
    path("ai/evaluate-response/", EvaluateResponseView.as_view(), name="ai-evaluate-response"),
    path("ai/evaluate-session/", EvaluateSessionView.as_view(), name="ai-evaluate-session"),
    path("ai/generate-feedback/", GenerateFeedbackView.as_view(), name="ai-generate-feedback"),
    path("ai/generate-practice-plan/", GeneratePracticePlanView.as_view(), name="ai-generate-practice-plan"),
]

