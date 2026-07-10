from decimal import Decimal

from django.db import transaction

from apps.habits.models import Habit
from apps.users.models import User


class HabitService:
    @staticmethod
    @transaction.atomic
    def create_habit(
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

        selected_days = custom_days or []
        if schedule_type == Habit.ScheduleType.CUSTOM:
            invalid_days = [
                day
                for day in selected_days
                if not isinstance(day, int) or day < 1 or day > 7
            ]
            if not selected_days:
                raise ValueError(
                    "Для пользовательского расписания выберите хотя бы один день."
                )
            if invalid_days:
                raise ValueError("Дни недели должны быть целыми числами от 1 до 7.")
        else:
            selected_days = []

        if habit_type == Habit.HabitType.BOOLEAN:
            target_value = None
            unit = ""
        elif target_value is None:
            raise ValueError("Для выбранного типа укажите целевое значение.")

        return Habit.objects.create(
            user=user,
            title=normalized_title,
            description=description.strip(),
            habit_type=habit_type,
            schedule_type=schedule_type,
            custom_days=selected_days,
            target_value=target_value,
            unit=unit.strip(),
        )
