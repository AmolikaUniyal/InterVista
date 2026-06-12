from datetime import timedelta

from django.db import transaction
from django.utils import timezone

from .models import PracticePlan, PracticeTask


class PracticePlanService:
    def create_practice_plan(self, evaluation):
        overall_goal = "Improve interview performance based on evaluation feedback."
        plan, _ = PracticePlan.objects.get_or_create(
            evaluation=evaluation,
            defaults={
                "candidate": evaluation.interview_session.candidate,
                "overall_goal": overall_goal,
                "completion_percentage": 0,
            },
        )
        return plan

    def generate_tasks_from_evaluation(self, evaluation):
        plan = self.create_practice_plan(evaluation)
        tasks = []
        weakness_map = {
            "communication": ("Communication Practice", "Practice concise and clear responses.", "communication", PracticeTask.Priority.MEDIUM),
            "technical": ("Technical Depth Practice", "Study core concepts and coding patterns.", "technical", PracticeTask.Priority.HIGH),
            "confidence": ("Confidence Building", "Practice mock interviews to strengthen delivery.", "confidence", PracticeTask.Priority.MEDIUM),
            "problem solving": ("Problem Solving Practice", "Work through timed algorithm and system design drills.", "problem solving", PracticeTask.Priority.HIGH),
        }

        for weakness in evaluation.weaknesses or []:
            lowered = weakness.lower()
            for key, (title, description, category, priority) in weakness_map.items():
                if key in lowered:
                    task, created = PracticeTask.objects.get_or_create(
                        evaluation=evaluation,
                        candidate=plan.candidate,
                        title=title,
                        defaults={
                            "description": description,
                            "category": category,
                            "priority": priority,
                            "status": PracticeTask.Status.PENDING,
                            "due_date": timezone.now().date() + timedelta(days=7),
                            "estimated_hours": 3,
                        },
                    )
                    if created:
                        tasks.append(task)
                    break

        self.calculate_completion_percentage(plan)
        return plan, tasks

    def calculate_completion_percentage(self, plan):
        tasks = plan.evaluation.practice_tasks.all()
        if not tasks.exists():
            plan.completion_percentage = 0
        else:
            completed = tasks.filter(status=PracticeTask.Status.COMPLETED).count()
            plan.completion_percentage = round((completed / tasks.count()) * 100, 2)
        plan.save(update_fields=["completion_percentage", "updated_at"])
        return plan.completion_percentage

    @transaction.atomic
    def update_progress(self, task, status):
        task.status = status
        task.save(update_fields=["status", "updated_at"])
        plan = task.evaluation.practice_plan
        self.calculate_completion_percentage(plan)
        return task
