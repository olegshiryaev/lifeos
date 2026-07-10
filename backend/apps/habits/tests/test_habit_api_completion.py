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
def test_complete_habit_api(client, user):
    habit = Habit.objects.create(
        user=user,
        title="Витамин D",
    )
    client.force_login(user)

    response = client.post(
        reverse(
            "habits:habit-complete",
            kwargs={"uuid": habit.uuid},
        ),
    )

    assert response.status_code == 201
    assert response.json()["completed"] is True
    assert response.json()["habit_uuid"] == str(habit.uuid)
    assert HabitEntry.objects.filter(
        habit=habit,
        date=timezone.localdate(),
    ).exists()


@pytest.mark.django_db
def test_complete_habit_api_is_idempotent(client, user):
    habit = Habit.objects.create(
        user=user,
        title="Витамин D",
    )
    client.force_login(user)
    url = reverse(
        "habits:habit-complete",
        kwargs={"uuid": habit.uuid},
    )

    first_response = client.post(url)
    second_response = client.post(url)

    assert first_response.status_code == 201
    assert second_response.status_code == 200
    assert (
        HabitEntry.objects.filter(
            habit=habit,
            date=timezone.localdate(),
        ).count()
        == 1
    )


@pytest.mark.django_db
def test_user_cannot_complete_foreign_habit(client, user):
    other_user = User.objects.create_user(
        username="other",
        email="other@example.com",
        password="test-password",
    )
    habit = Habit.objects.create(
        user=other_user,
        title="Чужая привычка",
    )
    client.force_login(user)

    response = client.post(
        reverse(
            "habits:habit-complete",
            kwargs={"uuid": habit.uuid},
        ),
    )

    assert response.status_code == 404


@pytest.mark.django_db
def test_habit_list_contains_completed_today(client, user):
    habit = Habit.objects.create(
        user=user,
        title="Витамин D",
    )
    HabitEntry.objects.create(
        habit=habit,
        date=timezone.localdate(),
        completed=True,
        completed_at=timezone.now(),
    )
    client.force_login(user)

    response = client.get(
        reverse("habits:habit-list"),
    )

    assert response.status_code == 200
    assert response.json()["results"][0]["completed_today"] is True
