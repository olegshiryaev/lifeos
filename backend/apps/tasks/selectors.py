from datetime import date

from django.db.models import QuerySet

from apps.tasks.models import Task
from apps.users.models import User


class TaskSelector:
    @staticmethod
    def for_user(user: User) -> QuerySet[Task]:
        return (
            Task.objects.filter(user=user)
            .select_related("goal")
            .order_by("-created_at")
        )

    @staticmethod
    def inbox_for_user(user: User) -> QuerySet[Task]:
        return TaskSelector.for_user(user).filter(
            status=Task.Status.INBOX,
        )

    @staticmethod
    def today_for_user(
        user: User,
        *,
        current_date: date,
    ) -> QuerySet[Task]:
        return TaskSelector.for_user(user).filter(
            status__in=[
                Task.Status.TODAY,
                Task.Status.IN_PROGRESS,
            ],
            due_date=current_date,
        )

    @staticmethod
    def overdue_for_user(
        user: User,
        *,
        current_date: date,
    ) -> QuerySet[Task]:
        return (
            TaskSelector.for_user(user)
            .filter(due_date__lt=current_date)
            .exclude(
                status__in=[
                    Task.Status.COMPLETED,
                    Task.Status.CANCELLED,
                    Task.Status.ARCHIVED,
                ]
            )
        )

    @staticmethod
    def completed_for_user(user: User) -> QuerySet[Task]:
        return TaskSelector.for_user(user).filter(
            status=Task.Status.COMPLETED,
        )
