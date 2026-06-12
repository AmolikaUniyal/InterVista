import uuid

from django.db import models


class FeedbackReport(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    interview_session = models.OneToOneField("interview_session.InterviewSession", on_delete=models.CASCADE, related_name="feedback_report")
    evaluation = models.OneToOneField("evaluation.Evaluation", on_delete=models.CASCADE, related_name="feedback_report")
    generated_report = models.TextField()
    strengths = models.JSONField(default=list, blank=True)
    weaknesses = models.JSONField(default=list, blank=True)
    recommendations = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Feedback {self.id}"

