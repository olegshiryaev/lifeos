from rest_framework import serializers

from apps.planning.models import Goal


class GoalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Goal
        fields = (
            "uuid",
            "title",
            "description",
            "category",
            "status",
            "deadline",
            "completed_at",
            "created_at",
            "updated_at",
        )
        read_only_fields = (
            "uuid",
            "completed_at",
            "created_at",
            "updated_at",
        )


class GoalCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Goal
        fields = (
            "title",
            "description",
            "category",
            "deadline",
        )


class GoalUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Goal
        fields = (
            "title",
            "description",
            "category",
            "status",
            "deadline",
        )
