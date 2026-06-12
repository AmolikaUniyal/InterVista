from rest_framework import serializers


class GenerateQuestionsSerializer(serializers.Serializer):
    role = serializers.CharField()
    domain = serializers.CharField()
    difficulty = serializers.CharField()
    number_of_questions = serializers.IntegerField(min_value=1, max_value=20)


class EvaluateResponseSerializer(serializers.Serializer):
    question = serializers.CharField()
    answer = serializers.CharField()


class EvaluateSessionSerializer(serializers.Serializer):
    session_id = serializers.UUIDField()


class GenerateFeedbackSerializer(serializers.Serializer):
    session_id = serializers.UUIDField()


class GeneratePracticePlanSerializer(serializers.Serializer):
    evaluation_id = serializers.UUIDField()

