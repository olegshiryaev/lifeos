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
        read_only_fields = (
            "uuid",
            "is_active",
            "created_at",
            "updated_at",
        )

    def validate_custom_days(self, value):
        if not isinstance(value, list):
            raise serializers.ValidationError(
                "Ожидается список дней недели.",
            )

        return value

    def create(self, validated_data):
        try:
            return HabitService.create_habit(
                user=self.context["request"].user,
                **validated_data,
            )
        except ValueError as error:
            raise serializers.ValidationError(
                {"detail": str(error)},
            ) from error

    def update(self, instance, validated_data):
        try:
            return HabitService.update_habit(
                habit=instance,
                title=validated_data.get("title"),
                description=validated_data.get("description"),
                habit_type=validated_data.get("habit_type"),
                schedule_type=validated_data.get("schedule_type"),
                custom_days=validated_data.get("custom_days"),
                target_value=validated_data.get("target_value"),
                unit=validated_data.get("unit"),
                custom_days_was_provided=("custom_days" in validated_data),
                target_value_was_provided=("target_value" in validated_data),
            )
        except ValueError as error:
            raise serializers.ValidationError(
                {"detail": str(error)},
            ) from error
