from django.db.models import QuerySet

from apps.planning.models import Goal
from apps.users.models import User


class GoalSelector:
    @staticmethod
    def for_user(user: User) -> QuerySet[Goal]:
        return Goal.objects.filter(user=user)

    @staticmethod
    def active_for_user(user: User) -> QuerySet[Goal]:
        return Goal.objects.filter(
            user=user,
            status=Goal.Status.ACTIVE,
        )
