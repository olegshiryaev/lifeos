from datetime import date

import pytest
from django.urls import reverse
from django.utils import timezone

from apps.habits.models import Habit, HabitEntry
from apps.users.models import User


@pytest.fixture
def user():
    return User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
    )


@pytest.mark.django_db
def test_today_returns_only_scheduled_active_habits(
    client,
    user,
    monkeypatch,
):
    target_date = date(2026, 7, 10)
    monkeypatch.setattr(
        timezone,
        "localdate",
        lambda: target_date,
    )

    every_day = Habit.objects.create(
        user=user,
        title="Витамин D",
        schedule_type=Habit.ScheduleType.EVERY_DAY,
    )
    weekdays = Habit.objects.create(
        user=user,
        title="Рабочая разминка",
        schedule_type=Habit.ScheduleType.WEEKDAYS,
    )
    custom_today = Habit.objects.create(
        user=user,
        title="Тренировка",
        schedule_type=Habit.ScheduleType.CUSTOM,
        custom_days=[5],
    )
    Habit.objects.create(
        user=user,
        title="Не сегодня",
        schedule_type=Habit.ScheduleType.CUSTOM,
        custom_days=[1],
    )
    Habit.objects.create(
        user=user,
        title="Отключена",
        is_active=False,
    )

    client.force_login(user)

    response = client.get(
        reverse("habits:habit-today"),
    )

    assert response.status_code == 200
    response_titles = {habit["title"] for habit in response.json()["habits"]}

    assert response_titles == {
        every_day.title,
        weekdays.title,
        custom_today.title,
    }


@pytest.mark.django_db
def test_today_contains_summary(client, user, monkeypatch):
    target_date = date(2026, 7, 10)
    monkeypatch.setattr(
        timezone,
        "localdate",
        lambda: target_date,
    )

    completed_habit = Habit.objects.create(
        user=user,
        title="Витамин D",
    )
    Habit.objects.create(
        user=user,
        title="Чтение",
    )
    HabitEntry.objects.create(
        habit=completed_habit,
        date=target_date,
        completed=True,
        completed_at=timezone.now(),
    )

    client.force_login(user)

    response = client.get(
        reverse("habits:habit-today"),
    )

    assert response.status_code == 200
    assert response.json()["date"] == "2026-07-10"
    assert response.json()["total"] == 2
    assert response.json()["completed"] == 1
    assert response.json()["remaining"] == 1
    assert response.json()["completion_rate"] == 50


@pytest.mark.django_db
def test_today_returns_only_current_user_habits(
    client,
    user,
):
    other_user = User.objects.create_user(
        username="other",
        email="other@example.com",
        password="test-password",
    )
    Habit.objects.create(
        user=user,
        title="Моя привычка",
    )
    Habit.objects.create(
        user=other_user,
        title="Чужая привычка",
    )

    client.force_login(user)

    response = client.get(
        reverse("habits:habit-today"),
    )

    assert response.status_code == 200
    assert response.json()["total"] == 1
    assert response.json()["habits"][0]["title"] == ("Моя привычка")
