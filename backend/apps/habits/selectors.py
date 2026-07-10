from datetime import date

from django.db.models import Exists, OuterRef, QuerySet

from apps.habits.models import Habit, HabitEntry
from apps.users.models import User


class HabitSelector:
    @staticmethod
    def for_user(
        *,
        user: User,
        entry_date: date | None = None,
    ) -> QuerySet[Habit]:
        target_date = entry_date or date.today()

        completed_entries = HabitEntry.objects.filter(
            habit_id=OuterRef("pk"),
            date=target_date,
            completed=True,
        )

        return (
            Habit.objects.filter(user=user)
            .annotate(
                completed_today=Exists(completed_entries),
            )
            .order_by("created_at")
        )

    @classmethod
    def active_for_user(
        cls,
        *,
        user: User,
        entry_date: date | None = None,
    ) -> QuerySet[Habit]:
        return cls.for_user(
            user=user,
            entry_date=entry_date,
        ).filter(is_active=True)
