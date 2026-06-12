from .models import Question


class QuestionService:
    @staticmethod
    def create_question(validated_data):
        return Question.objects.create(**validated_data)

    @staticmethod
    def update_question(instance, validated_data):
        for field, value in validated_data.items():
            setattr(instance, field, value)
        instance.save()
        return instance

