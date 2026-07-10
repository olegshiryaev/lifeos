from rest_framework import serializers

from apps.habits.models import Habit
from apps.habits.services import HabitService


class HabitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Habit
        fields = (
            "uuid",
            "title",
            "description",
            "habit_type",
            "schedule_type",
            "custom_days",
            "target_value",
            "unit",
            "is_active",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("uuid", "is_active", "created_at", "updated_at")

    def validate_custom_days(self, value):
        if not isinstance(value, list):
            raise serializers.ValidationError("Ожидается список дней недели.")
        return value

    def create(self, validated_data):
        try:
            return HabitService.create_habit(
                user=self.context["request"].user, **validated_data
            )
        except ValueError as error:
            raise serializers.ValidationError({"detail": str(error)}) from error
