from django.db.models import QuerySet

from apps.habits.models import Habit
from apps.users.models import User


class HabitSelector:
    @staticmethod
    def for_user(*, user: User) -> QuerySet[Habit]:
        return Habit.objects.filter(user=user).order_by("created_at")

    @classmethod
    def active_for_user(cls, *, user: User) -> QuerySet[Habit]:
        return cls.for_user(user=user).filter(is_active=True)
