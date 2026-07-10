from datetime import date
from decimal import Decimal

from django.db import transaction
from django.utils import timezone

from apps.habits.models import Habit, HabitEntry
from apps.users.models import User


class HabitService:
    @staticmethod
    def _normalize_values(
        *,
        habit_type: str,
        schedule_type: str,
        custom_days: list[int] | None,
        target_value: Decimal | None,
        unit: str,
    ) -> tuple[list[int], Decimal | None, str]:
        selected_days = custom_days or []

        if schedule_type == Habit.ScheduleType.CUSTOM:
            invalid_days = [
                day
                for day in selected_days
                if not isinstance(day, int) or day < 1 or day > 7
            ]

            if not selected_days:
                raise ValueError(
                    "Для пользовательского расписания выберите хотя бы один день.",
                )

            if invalid_days:
                raise ValueError(
                    "Дни недели должны быть целыми числами от 1 до 7.",
                )
        else:
            selected_days = []

        if habit_type == Habit.HabitType.BOOLEAN:
            target_value = None
            unit = ""
        elif target_value is None:
            raise ValueError(
                "Для выбранного типа укажите целевое значение.",
            )

        return selected_days, target_value, unit.strip()

    @classmethod
    @transaction.atomic
    def create_habit(
        cls,
        *,
        user: User,
        title: str,
        description: str = "",
        habit_type: str = Habit.HabitType.BOOLEAN,
        schedule_type: str = Habit.ScheduleType.EVERY_DAY,
        custom_days: list[int] | None = None,
        target_value: Decimal | None = None,
        unit: str = "",
    ) -> Habit:
        normalized_title = title.strip()

        if not normalized_title:
            raise ValueError("Название привычки обязательно.")

        selected_days, target_value, normalized_unit = cls._normalize_values(
            habit_type=habit_type,
            schedule_type=schedule_type,
            custom_days=custom_days,
            target_value=target_value,
            unit=unit,
        )

        return Habit.objects.create(
            user=user,
            title=normalized_title,
            description=description.strip(),
            habit_type=habit_type,
            schedule_type=schedule_type,
            custom_days=selected_days,
            target_value=target_value,
            unit=normalized_unit,
        )

    @classmethod
    @transaction.atomic
    def update_habit(
        cls,
        *,
        habit: Habit,
        title: str | None = None,
        description: str | None = None,
        habit_type: str | None = None,
        schedule_type: str | None = None,
        custom_days: list[int] | None = None,
        target_value: Decimal | None = None,
        unit: str | None = None,
        target_value_was_provided: bool = False,
        custom_days_was_provided: bool = False,
    ) -> Habit:
        next_title = habit.title if title is None else title.strip()

        if not next_title:
            raise ValueError("Название привычки обязательно.")

        next_description = (
            habit.description if description is None else description.strip()
        )
        next_habit_type = habit_type or habit.habit_type
        next_schedule_type = schedule_type or habit.schedule_type

        next_custom_days = (
            custom_days if custom_days_was_provided else habit.custom_days
        )
        next_target_value = (
            target_value if target_value_was_provided else habit.target_value
        )
        next_unit = habit.unit if unit is None else unit

        (
            next_custom_days,
            next_target_value,
            next_unit,
        ) = cls._normalize_values(
            habit_type=next_habit_type,
            schedule_type=next_schedule_type,
            custom_days=next_custom_days,
            target_value=next_target_value,
            unit=next_unit,
        )

        habit.title = next_title
        habit.description = next_description
        habit.habit_type = next_habit_type
        habit.schedule_type = next_schedule_type
        habit.custom_days = next_custom_days
        habit.target_value = next_target_value
        habit.unit = next_unit

        habit.save(
            update_fields=(
                "title",
                "description",
                "habit_type",
                "schedule_type",
                "custom_days",
                "target_value",
                "unit",
                "updated_at",
            ),
        )

        return habit

    @staticmethod
    @transaction.atomic
    def complete_habit(
        *,
        habit: Habit,
        entry_date: date | None = None,
    ) -> tuple[HabitEntry, bool]:
        target_date = entry_date or timezone.localdate()
        completed_at = timezone.now()

        entry, created = HabitEntry.objects.get_or_create(
            habit=habit,
            date=target_date,
            defaults={
                "completed": True,
                "completed_at": completed_at,
            },
        )

        if not created and not entry.completed:
            entry.completed = True
            entry.completed_at = completed_at
            entry.save(
                update_fields=(
                    "completed",
                    "completed_at",
                    "updated_at",
                ),
            )

        return entry, created
