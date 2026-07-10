from datetime import date

import pytest
from django.utils import timezone

from apps.habits.models import Habit, HabitEntry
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
def test_complete_habit_creates_entry(user):
    habit = Habit.objects.create(
        user=user,
        title="Витамин D",
    )

    entry, created = HabitService.complete_habit(
        habit=habit,
        entry_date=date(2026, 7, 10),
    )

    assert created is True
    assert entry.habit == habit
    assert entry.date == date(2026, 7, 10)
    assert entry.completed is True
    assert entry.completed_at is not None


@pytest.mark.django_db
def test_complete_habit_is_idempotent(user):
    habit = Habit.objects.create(
        user=user,
        title="Витамин D",
    )

    first_entry, first_created = HabitService.complete_habit(
        habit=habit,
        entry_date=date(2026, 7, 10),
    )
    second_entry, second_created = HabitService.complete_habit(
        habit=habit,
        entry_date=date(2026, 7, 10),
    )

    assert first_created is True
    assert second_created is False
    assert second_entry.pk == first_entry.pk
    assert (
        HabitEntry.objects.filter(
            habit=habit,
            date=date(2026, 7, 10),
        ).count()
        == 1
    )


@pytest.mark.django_db
def test_complete_habit_uses_local_date(user, monkeypatch):
    habit = Habit.objects.create(
        user=user,
        title="Витамин D",
    )
    expected_date = date(2026, 7, 10)

    monkeypatch.setattr(
        timezone,
        "localdate",
        lambda: expected_date,
    )

    entry, _ = HabitService.complete_habit(
        habit=habit,
    )

    assert entry.date == expected_date
