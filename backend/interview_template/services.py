from .models import InterviewTemplate


class InterviewTemplateService:
    @staticmethod
    def create_template(validated_data):
        return InterviewTemplate.objects.create(**validated_data)

    @staticmethod
    def update_template(instance, validated_data):
        for field, value in validated_data.items():
            setattr(instance, field, value)
        instance.save()
        return instance

