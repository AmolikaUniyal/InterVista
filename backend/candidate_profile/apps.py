from django.apps import AppConfig


class CandidateProfileConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "candidate_profile"

    def ready(self):
        import candidate_profile.signals  # noqa: F401

