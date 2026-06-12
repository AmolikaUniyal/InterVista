import uuid

from django.db import models


class Rubric(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    communication_weight = models.PositiveIntegerField()
    technical_weight = models.PositiveIntegerField()
    confidence_weight = models.PositiveIntegerField()
    problem_solving_weight = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    def clean(self):
        from django.core.exceptions import ValidationError

        total = (
            self.communication_weight
            + self.technical_weight
            + self.confidence_weight
            + self.problem_solving_weight
        )
        if total != 100:
            raise ValidationError("Rubric weights must total 100.")

    def save(self, *args, **kwargs):
        self.full_clean()
        return super().save(*args, **kwargs)


class Evaluation(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    interview_session = models.OneToOneField(
        "interview_session.InterviewSession",
        on_delete=models.CASCADE,
        related_name="evaluation",
    )
    rubric = models.ForeignKey(Rubric, on_delete=models.PROTECT, related_name="evaluations")
    communication_score = models.DecimalField(max_digits=5, decimal_places=2)
    technical_score = models.DecimalField(max_digits=5, decimal_places=2)
    confidence_score = models.DecimalField(max_digits=5, decimal_places=2)
    problem_solving_score = models.DecimalField(max_digits=5, decimal_places=2)
    overall_score = models.DecimalField(max_digits=5, decimal_places=2)
    ai_summary = models.TextField()
    strengths = models.JSONField(default=list, blank=True)
    weaknesses = models.JSONField(default=list, blank=True)
    recommendations = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Evaluation {self.id}"
