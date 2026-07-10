from rest_framework import serializers

from apps.planning.models import Goal
from apps.tasks.models import Task
from apps.tasks.services import TaskService


class TaskGoalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Goal
        fields = (
            "uuid",
            "title",
        )


class TaskSerializer(serializers.ModelSerializer):
    goal = TaskGoalSerializer(read_only=True)
    goal_uuid = serializers.UUIDField(
        allow_null=True,
        required=False,
        write_only=True,
    )

    class Meta:
        model = Task
        fields = (
            "uuid",
            "title",
            "description",
            "status",
            "priority",
            "due_date",
            "goal",
            "goal_uuid",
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

    def validate_goal_uuid(self, value):
        if value is None:
            return None

        user = self.context["request"].user

        if not Goal.objects.filter(
            user=user,
            uuid=value,
        ).exists():
            raise serializers.ValidationError(
                "Цель не найдена.",
            )

        return value

    def create(self, validated_data):
        goal_uuid = validated_data.pop("goal_uuid", None)
        goal = None

        if goal_uuid is not None:
            goal = Goal.objects.get(
                user=self.context["request"].user,
                uuid=goal_uuid,
            )

        return TaskService.create_task(
            user=self.context["request"].user,
            goal=goal,
            **validated_data,
        )

    def update(self, instance, validated_data):
        goal_uuid = validated_data.pop(
            "goal_uuid",
            serializers.empty,
        )

        if goal_uuid is not serializers.empty:
            validated_data["goal"] = (
                None
                if goal_uuid is None
                else Goal.objects.get(
                    user=self.context["request"].user,
                    uuid=goal_uuid,
                )
            )

        return TaskService.update_task(
            task=instance,
            actor=self.context["request"].user,
            **validated_data,
        )


class TaskReopenSerializer(serializers.Serializer):
    status = serializers.ChoiceField(
        choices=(
            Task.Status.INBOX,
            Task.Status.PLANNED,
            Task.Status.TODAY,
            Task.Status.IN_PROGRESS,
        ),
        default=Task.Status.INBOX,
        required=False,
    )
