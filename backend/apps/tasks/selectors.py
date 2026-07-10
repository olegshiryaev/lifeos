from datetime import date, timedelta

from django.db.models import Count, Q, QuerySet
from django.utils import timezone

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
        return (
            TaskSelector.for_user(user)
            .filter(
                due_date=current_date,
            )
            .exclude(
                status__in=[
                    Task.Status.COMPLETED,
                    Task.Status.CANCELLED,
                    Task.Status.ARCHIVED,
                ]
            )
            .order_by(
                "-priority",
                "created_at",
            )
        )

    @staticmethod
    def overdue_for_user(
        user: User,
        *,
        current_date: date,
    ) -> QuerySet[Task]:
        return (
            TaskSelector.for_user(user)
            .filter(
                due_date__lt=current_date,
            )
            .exclude(
                status__in=[
                    Task.Status.COMPLETED,
                    Task.Status.CANCELLED,
                    Task.Status.ARCHIVED,
                ]
            )
            .order_by(
                "due_date",
                "-priority",
                "created_at",
            )
        )

    @staticmethod
    def completed_for_user(user: User) -> QuerySet[Task]:
        return (
            TaskSelector.for_user(user)
            .filter(
                status=Task.Status.COMPLETED,
            )
            .order_by("-completed_at")
        )

    @staticmethod
    def completed_today_for_user(
        user: User,
        *,
        current_date: date,
    ) -> QuerySet[Task]:
        return TaskSelector.completed_for_user(user).filter(
            completed_at__date=current_date,
        )

    @staticmethod
    def upcoming_for_user(
        user: User,
        *,
        current_date: date,
        days: int,
    ) -> QuerySet[Task]:
        end_date = current_date + timedelta(days=days)

        return (
            TaskSelector.for_user(user)
            .filter(
                due_date__gt=current_date,
                due_date__lte=end_date,
            )
            .exclude(
                status__in=[
                    Task.Status.COMPLETED,
                    Task.Status.CANCELLED,
                    Task.Status.ARCHIVED,
                ]
            )
            .order_by(
                "due_date",
                "-priority",
                "created_at",
            )
        )

    @staticmethod
    def summary_for_user(
        user: User,
        *,
        current_date: date | None = None,
    ) -> dict[str, int]:
        current_date = current_date or timezone.localdate()

        summary = Task.objects.filter(user=user).aggregate(
            inbox=Count(
                "id",
                filter=Q(status=Task.Status.INBOX),
            ),
            today=Count(
                "id",
                filter=Q(due_date=current_date)
                & ~Q(
                    status__in=[
                        Task.Status.COMPLETED,
                        Task.Status.CANCELLED,
                        Task.Status.ARCHIVED,
                    ]
                ),
            ),
            overdue=Count(
                "id",
                filter=Q(due_date__lt=current_date)
                & ~Q(
                    status__in=[
                        Task.Status.COMPLETED,
                        Task.Status.CANCELLED,
                        Task.Status.ARCHIVED,
                    ]
                ),
            ),
            completed_today=Count(
                "id",
                filter=Q(
                    status=Task.Status.COMPLETED,
                    completed_at__date=current_date,
                ),
            ),
        )

        return {
            "inbox": summary["inbox"],
            "today": summary["today"],
            "overdue": summary["overdue"],
            "completed_today": summary["completed_today"],
        }
