from typing import Any

from django.db import transaction
from django.utils import timezone

from apps.planning.models import Goal
from apps.timeline.models import TimelineEvent
from apps.timeline.services import TimelineService
from apps.users.models import User


class GoalService:
    @staticmethod
    @transaction.atomic
    def create_goal(
        *,
        user: User,
        title: str,
        description: str = "",
        category: str = Goal.Category.OTHER,
        deadline: Any = None,
    ) -> Goal:
        goal = Goal.objects.create(
            user=user,
            title=title,
            description=description,
            category=category,
            deadline=deadline,
        )

        TimelineService.record(
            user=user,
            actor=user,
            event_type=TimelineEvent.EventType.GOAL_CREATED,
            title="Создана цель",
            description=goal.title,
            payload={
                "goal_uuid": str(goal.uuid),
                "category": goal.category,
            },
        )

        return goal

    @staticmethod
    @transaction.atomic
    def update_goal(
        *,
        goal: Goal,
        actor: User,
        **data: Any,
    ) -> Goal:
        old_status = goal.status

        for field, value in data.items():
            setattr(goal, field, value)

        if (
            old_status != Goal.Status.COMPLETED
            and goal.status == Goal.Status.COMPLETED
            and goal.completed_at is None
        ):
            goal.completed_at = timezone.now()

            TimelineService.record(
                user=goal.user,
                actor=actor,
                event_type=TimelineEvent.EventType.GOAL_COMPLETED,
                title="Цель завершена",
                description=goal.title,
                payload={
                    "goal_uuid": str(goal.uuid),
                    "category": goal.category,
                },
            )

        goal.save()
        return goal
