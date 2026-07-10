from rest_framework import serializers

from apps.home.contracts import HomeDashboard


class GreetingCardSerializer(serializers.Serializer):
    message = serializers.CharField()
    date = serializers.DateField()
    weekday = serializers.CharField()


class FocusCardSerializer(serializers.Serializer):
    title = serializers.CharField(allow_null=True)
    subtitle = serializers.CharField(allow_null=True)


class TodayCardSerializer(serializers.Serializer):
    tasks = serializers.IntegerField(min_value=0)
    events = serializers.IntegerField(min_value=0)
    habits = serializers.IntegerField(min_value=0)


class GoalsCardSerializer(serializers.Serializer):
    active = serializers.IntegerField(min_value=0)
    completed = serializers.IntegerField(min_value=0)
    completion_rate = serializers.IntegerField(min_value=0, max_value=100)


class TimelineItemSerializer(serializers.Serializer):
    title = serializers.CharField()
    description = serializers.CharField()
    event_type = serializers.CharField()
    occurred_at = serializers.DateTimeField()


class QuickActionSerializer(serializers.Serializer):
    type = serializers.CharField()
    label = serializers.CharField()


class HomeDashboardSerializer(serializers.Serializer):
    greeting = GreetingCardSerializer()
    focus = FocusCardSerializer()
    today = TodayCardSerializer()
    goals = GoalsCardSerializer()
    timeline = TimelineItemSerializer(many=True)
    quick_actions = QuickActionSerializer(many=True)

    def to_representation(self, instance: HomeDashboard) -> dict:
        return super().to_representation(instance)
