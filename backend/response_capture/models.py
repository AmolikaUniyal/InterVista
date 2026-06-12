import uuid

from django.db import models


def response_upload_path(instance, filename):
    return f"responses/{instance.interview_session_id}/{filename}"


class Response(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    interview_session = models.ForeignKey("interview_session.InterviewSession", on_delete=models.CASCADE, related_name="responses")
    question = models.ForeignKey("question_bank.Question", on_delete=models.CASCADE, related_name="responses")
    answer_text = models.TextField(blank=True)
    transcript = models.TextField(blank=True)
    audio_file = models.FileField(upload_to=response_upload_path, blank=True, null=True)
    video_file = models.FileField(upload_to=response_upload_path, blank=True, null=True)
    response_time = models.PositiveIntegerField(blank=True, null=True, help_text="Response time in seconds")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.interview_session_id} - {self.question_id}"

