from decimal import Decimal

import pytest

from apps.habits.models import Habit
from apps.habits.services import HabitService
from apps.users.models import User


@pytest.fixture
def user():
    return User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
    )


@pytest.mark.django_db
def test_create_boolean_habit(user):
    habit = HabitService.create_habit(
        user=user, title="  Витамин D  ", description="После завтрака"
    )
    assert habit.user == user
    assert habit.title == "Витамин D"
    assert habit.habit_type == Habit.HabitType.BOOLEAN
    assert habit.target_value is None
    assert habit.custom_days == []


@pytest.mark.django_db
def test_create_counter_habit(user):
    habit = HabitService.create_habit(
        user=user,
        title="Вода",
        habit_type=Habit.HabitType.COUNTER,
        target_value=Decimal("8"),
        unit="стаканов",
    )
    assert habit.target_value == Decimal("8")
    assert habit.unit == "стаканов"


@pytest.mark.django_db
def test_custom_schedule_requires_days(user):
    with pytest.raises(ValueError, match="выберите хотя бы один день"):
        HabitService.create_habit(
            user=user, title="Тренировка", schedule_type=Habit.ScheduleType.CUSTOM
        )
