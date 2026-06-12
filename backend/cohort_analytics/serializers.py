from rest_framework import serializers


class CandidateDashboardSerializer(serializers.Serializer):
    total_interviews = serializers.IntegerField()
    completed_interviews = serializers.IntegerField()
    average_score = serializers.DecimalField(max_digits=5, decimal_places=2)
    highest_score = serializers.DecimalField(max_digits=5, decimal_places=2)
    lowest_score = serializers.DecimalField(max_digits=5, decimal_places=2)
    practice_plan_completion = serializers.DecimalField(max_digits=5, decimal_places=2)
    technical_score_trend = serializers.ListField(child=serializers.DictField())
    communication_score_trend = serializers.ListField(child=serializers.DictField())
    confidence_score_trend = serializers.ListField(child=serializers.DictField())
    problem_solving_trend = serializers.ListField(child=serializers.DictField())


class AdminDashboardSerializer(serializers.Serializer):
    total_candidates = serializers.IntegerField()
    active_candidates = serializers.IntegerField()
    total_interviews = serializers.IntegerField()
    completed_interviews = serializers.IntegerField()
    average_platform_score = serializers.DecimalField(max_digits=5, decimal_places=2)
    most_common_weaknesses = serializers.ListField(child=serializers.DictField())
    most_common_strengths = serializers.ListField(child=serializers.DictField())
    top_performing_candidates = serializers.ListField(child=serializers.DictField())


class PerformanceTrendSerializer(serializers.Serializer):
    points = serializers.ListField(child=serializers.DictField())


class DomainAnalyticsSerializer(serializers.Serializer):
    domains = serializers.ListField(child=serializers.DictField())


class SkillAnalyticsSerializer(serializers.Serializer):
    skills = serializers.ListField(child=serializers.DictField())


class CompletionMetricsSerializer(serializers.Serializer):
    completion_rate = serializers.DecimalField(max_digits=5, decimal_places=2)
    completed_tasks = serializers.IntegerField()
    total_tasks = serializers.IntegerField()

