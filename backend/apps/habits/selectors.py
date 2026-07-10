from datetime import date

from django.db.models import Exists, OuterRef, Q, QuerySet

from apps.habits.models import Habit, HabitEntry
from apps.users.models import User


class HabitSelector:
    @staticmethod
    def _with_completed_for_date(
        *,
        queryset: QuerySet[Habit],
        entry_date: date,
    ) -> QuerySet[Habit]:
        completed_entries = HabitEntry.objects.filter(
            habit_id=OuterRef("pk"),
            date=entry_date,
            completed=True,
        )

        return queryset.annotate(
            completed_today=Exists(completed_entries),
        )

    @classmethod
    def for_user(
        cls,
        *,
        user: User,
        entry_date: date | None = None,
    ) -> QuerySet[Habit]:
        target_date = entry_date or date.today()

        return cls._with_completed_for_date(
            queryset=Habit.objects.filter(user=user),
            entry_date=target_date,
        ).order_by("created_at")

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

    @classmethod
    def scheduled_for_date(
        cls,
        *,
        user: User,
        target_date: date,
    ) -> QuerySet[Habit]:
        weekday = target_date.isoweekday()

        schedule_filter = Q(
            schedule_type=Habit.ScheduleType.EVERY_DAY,
        )

        if weekday <= 5:
            schedule_filter |= Q(
                schedule_type=Habit.ScheduleType.WEEKDAYS,
            )

        schedule_filter |= Q(
            schedule_type=Habit.ScheduleType.CUSTOM,
            custom_days__contains=[weekday],
        )

        queryset = Habit.objects.filter(
            user=user,
            is_active=True,
        ).filter(schedule_filter)

        return cls._with_completed_for_date(
            queryset=queryset,
            entry_date=target_date,
        ).order_by(
            "completed_today",
            "created_at",
        )
