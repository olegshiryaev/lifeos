import pytest
from django.urls import reverse

from apps.planning.models import Goal
from apps.timeline.models import TimelineEvent
from apps.timeline.services import TimelineService
from apps.users.models import User


@pytest.mark.django_db
def test_home_requires_authentication(client):
    response = client.get(reverse("home:home"))

    assert response.status_code == 403


@pytest.mark.django_db
def test_home_returns_dashboard_contract(client):
    user = User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
        first_name="Олег",
    )
    Goal.objects.create(
        user=user,
        title="Активная цель",
        status=Goal.Status.ACTIVE,
    )
    Goal.objects.create(
        user=user,
        title="Завершённая цель",
        status=Goal.Status.COMPLETED,
    )
    TimelineService.record(
        user=user,
        event_type=TimelineEvent.EventType.SYSTEM,
        title="Тестовое событие",
    )

    client.force_login(user)

    response = client.get(reverse("home:home"))

    assert response.status_code == 200

    data = response.json()

    assert set(data) == {
        "greeting",
        "focus",
        "today",
        "goals",
        "timeline",
        "quick_actions",
    }
    assert data["greeting"]["message"].endswith(", Олег")
    assert data["greeting"]["date"]
    assert data["greeting"]["weekday"]

    assert data["focus"] == {
        "title": None,
        "subtitle": None,
    }
    assert data["today"] == {
        "tasks": 0,
        "events": 0,
        "habits": 0,
    }
    assert data["goals"] == {
        "active": 1,
        "completed": 1,
        "completion_rate": 50,
    }
    assert data["timeline"][0]["title"] == "Тестовое событие"
    assert data["quick_actions"] == [
        {
            "type": "task",
            "label": "Новая задача",
        },
        {
            "type": "goal",
            "label": "Новая цель",
        },
        {
            "type": "note",
            "label": "Новая заметка",
        },
    ]


@pytest.mark.django_db
def test_home_contains_only_current_user_data(client):
    user = User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
    )
    other_user = User.objects.create_user(
        username="alex",
        email="alex@example.com",
        password="test-password",
    )

    Goal.objects.create(
        user=user,
        title="Моя цель",
        status=Goal.Status.ACTIVE,
    )
    Goal.objects.create(
        user=other_user,
        title="Чужая цель",
        status=Goal.Status.ACTIVE,
    )

    TimelineService.record(
        user=user,
        event_type=TimelineEvent.EventType.SYSTEM,
        title="Моё событие",
    )
    TimelineService.record(
        user=other_user,
        event_type=TimelineEvent.EventType.SYSTEM,
        title="Чужое событие",
    )

    client.force_login(user)

    response = client.get(reverse("home:home"))

    assert response.status_code == 200

    data = response.json()
    timeline_titles = [item["title"] for item in data["timeline"]]

    assert data["goals"]["active"] == 1
    assert "Моё событие" in timeline_titles
    assert "Чужое событие" not in timeline_titles
