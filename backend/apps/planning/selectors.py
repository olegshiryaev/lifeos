from django.db.models import QuerySet

from apps.planning.models import Goal
from apps.users.models import User


class GoalSelector:
    @staticmethod
    def for_user(user: User) -> QuerySet[Goal]:
        return Goal.objects.filter(user=user).order_by("-created_at")

    @staticmethod
    def active_for_user(user: User) -> QuerySet[Goal]:
        return Goal.objects.filter(
            user=user,
            status=Goal.Status.ACTIVE,
        ).order_by("deadline", "-created_at")

    @staticmethod
    def completed_for_user(user: User) -> QuerySet[Goal]:
        return Goal.objects.filter(
            user=user,
            status=Goal.Status.COMPLETED,
        ).order_by("-completed_at", "-updated_at")
