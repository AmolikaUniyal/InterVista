from django.db import transaction

from .models import CandidateProfile


class CandidateProfileService:
    @staticmethod
    def get_or_create_for_user(user):
        profile, _ = CandidateProfile.objects.get_or_create(user=user)
        return profile

    @staticmethod
    @transaction.atomic
    def update_profile(user, validated_data):
        profile = CandidateProfileService.get_or_create_for_user(user)
        for field, value in validated_data.items():
            setattr(profile, field, value)
        profile.save()
        return profile

    @staticmethod
    @transaction.atomic
    def upload_resume(user, resume):
        profile = CandidateProfileService.get_or_create_for_user(user)
        profile.resume = resume
        profile.save(update_fields=["resume", "updated_at"])
        return profile

