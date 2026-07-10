from datetime import date, timedelta
from typing import Any

from django.db import transaction
from django.utils import timezone

from apps.planning.models import Goal
from apps.tasks.models import Task
from apps.timeline.services import TimelineService
from apps.users.models import User
from common.events import (
    TaskCompletedEvent,
    TaskCreatedEvent,
    TaskMovedToTodayEvent,
    TaskUpdatedEvent,
)


class TaskService:
    @staticmethod
    @transaction.atomic
    def create_task(
        *,
        user: User,
        title: str,
        description: str = "",
        status: str = Task.Status.INBOX,
        priority: str = Task.Priority.MEDIUM,
        due_date: date | None = None,
        goal: Goal | None = None,
    ) -> Task:
        if goal is not None and goal.user_id != user.id:
            raise ValueError("Task goal must belong to the same user.")

        task = Task.objects.create(
            user=user,
            goal=goal,
            title=title,
            description=description,
            status=status,
            priority=priority,
            due_date=due_date,
        )

        TimelineService.record_domain_event(
            TaskCreatedEvent(
                user=user,
                actor=user,
                title="Создана задача",
                description=task.title,
                payload=TaskService._event_payload(task),
            )
        )

        return task

    @staticmethod
    @transaction.atomic
    def update_task(
        *,
        task: Task,
        actor: User,
        **data: Any,
    ) -> Task:
        goal = data.get("goal")

        if goal is not None and goal.user_id != task.user_id:
            raise ValueError("Task goal must belong to the same user.")

        protected_fields = {
            "user",
            "completed_at",
        }
        changed_fields: list[str] = []

        for field, value in data.items():
            if field in protected_fields:
                continue

            if getattr(task, field) != value:
                setattr(task, field, value)
                changed_fields.append(field)

        if changed_fields:
            task.save(update_fields=[*changed_fields, "updated_at"])

            TimelineService.record_domain_event(
                TaskUpdatedEvent(
                    user=task.user,
                    actor=actor,
                    title="Задача обновлена",
                    description=task.title,
                    payload={
                        **TaskService._event_payload(task),
                        "changed_fields": changed_fields,
                    },
                )
            )

        return task

    @staticmethod
    @transaction.atomic
    def complete_task(
        *,
        task: Task,
        actor: User,
    ) -> Task:
        if task.status == Task.Status.COMPLETED:
            return task

        task.status = Task.Status.COMPLETED
        task.completed_at = timezone.now()
        task.save(
            update_fields=[
                "status",
                "completed_at",
                "updated_at",
            ]
        )

        TimelineService.record_domain_event(
            TaskCompletedEvent(
                user=task.user,
                actor=actor,
                title="Задача завершена",
                description=task.title,
                payload=TaskService._event_payload(task),
            )
        )

        return task

    @staticmethod
    @transaction.atomic
    def move_to_today(
        *,
        task: Task,
        actor: User,
        current_date: date,
    ) -> Task:
        if task.status == Task.Status.COMPLETED:
            raise ValueError("Completed task must be reopened first.")

        task.status = Task.Status.TODAY
        task.due_date = current_date
        task.save(
            update_fields=[
                "status",
                "due_date",
                "updated_at",
            ]
        )

        TimelineService.record_domain_event(
            TaskMovedToTodayEvent(
                user=task.user,
                actor=actor,
                title="Задача перенесена на сегодня",
                description=task.title,
                payload=TaskService._event_payload(task),
            )
        )

        return task

    @staticmethod
    @transaction.atomic
    def move_to_tomorrow(
        *,
        task: Task,
        actor: User,
        current_date: date,
    ) -> Task:
        if task.status == Task.Status.COMPLETED:
            raise ValueError("Completed task must be reopened first.")

        task.status = Task.Status.PLANNED
        task.due_date = current_date + timedelta(days=1)
        task.save(
            update_fields=[
                "status",
                "due_date",
                "updated_at",
            ]
        )

        TimelineService.record_domain_event(
            TaskUpdatedEvent(
                user=task.user,
                actor=actor,
                title="Задача перенесена на завтра",
                description=task.title,
                payload=TaskService._event_payload(task),
            )
        )

        return task

    @staticmethod
    def _event_payload(task: Task) -> dict[str, Any]:
        return {
            "task_uuid": str(task.uuid),
            "status": task.status,
            "priority": task.priority,
            "goal_uuid": str(task.goal.uuid) if task.goal else None,
        }
