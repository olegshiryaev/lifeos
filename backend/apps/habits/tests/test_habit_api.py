import pytest
from django.urls import reverse

from apps.habits.models import Habit
from apps.users.models import User


@pytest.fixture
def user():
    return User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
    )


@pytest.mark.django_db
def test_create_habit_api(client, user):
    client.force_login(user)

    response = client.post(
        reverse("habits:habit-list"),
        data={
            "title": "Читать книгу",
            "description": "Минимум 20 минут",
            "habit_type": "duration",
            "schedule_type": "every_day",
            "target_value": "20",
            "unit": "мин",
        },
        content_type="application/json",
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Читать книгу"
    assert Habit.objects.filter(
        user=user,
        title="Читать книгу",
    ).exists()


@pytest.mark.django_db
def test_list_returns_only_current_user_habits(client, user):
    other_user = User.objects.create_user(
        username="other",
        email="other@example.com",
        password="test-password",
    )
    Habit.objects.create(user=user, title="Моя привычка")
    Habit.objects.create(
        user=other_user,
        title="Чужая привычка",
    )

    client.force_login(user)

    response = client.get(reverse("habits:habit-list"))

    assert response.status_code == 200
    assert response.json()["count"] == 1
    assert response.json()["results"][0]["title"] == ("Моя привычка")


@pytest.mark.django_db
def test_anonymous_user_cannot_access_habits(client):
    response = client.get(reverse("habits:habit-list"))

    assert response.status_code in {401, 403}


@pytest.mark.django_db
def test_update_habit_api(client, user):
    habit = Habit.objects.create(
        user=user,
        title="Вода",
    )
    client.force_login(user)

    response = client.patch(
        reverse(
            "habits:habit-detail",
            kwargs={"uuid": habit.uuid},
        ),
        data={
            "title": "Пить воду",
            "habit_type": "counter",
            "target_value": "8",
            "unit": "стаканов",
        },
        content_type="application/json",
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Пить воду"
    assert response.json()["target_value"] == "8.00"

    habit.refresh_from_db()

    assert habit.title == "Пить воду"
    assert habit.habit_type == Habit.HabitType.COUNTER


@pytest.mark.django_db
def test_update_habit_rejects_empty_custom_schedule(
    client,
    user,
):
    habit = Habit.objects.create(
        user=user,
        title="Тренировка",
    )
    client.force_login(user)

    response = client.patch(
        reverse(
            "habits:habit-detail",
            kwargs={"uuid": habit.uuid},
        ),
        data={
            "schedule_type": "custom",
            "custom_days": [],
        },
        content_type="application/json",
    )

    assert response.status_code == 400


@pytest.mark.django_db
def test_user_cannot_update_foreign_habit(client, user):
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

    response = client.patch(
        reverse(
            "habits:habit-detail",
            kwargs={"uuid": habit.uuid},
        ),
        data={"title": "Попытка изменения"},
        content_type="application/json",
    )

    assert response.status_code == 404
