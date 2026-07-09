import pytest
from django.urls import reverse

from apps.timeline.models import TimelineEvent
from apps.timeline.services import TimelineService
from apps.users.models import User


@pytest.mark.django_db
def test_timeline_requires_authentication(client):
    response = client.get(reverse("timeline:timeline-list"))

    assert response.status_code == 403


@pytest.mark.django_db
def test_timeline_returns_only_current_user_events(client):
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

    TimelineService.record(
        user=user,
        event_type=TimelineEvent.EventType.SYSTEM,
        title="Событие Олега",
    )
    TimelineService.record(
        user=other_user,
        event_type=TimelineEvent.EventType.SYSTEM,
        title="Чужое событие",
    )

    client.force_login(user)

    response = client.get(reverse("timeline:timeline-list"))

    assert response.status_code == 200
    assert response.json()["count"] == 2

    titles = [item["title"] for item in response.json()["results"]]

    assert "Событие Олега" in titles
    assert "Профиль создан" in titles
    assert "Чужое событие" not in titles


@pytest.mark.django_db
def test_profile_creation_adds_timeline_event():
    user = User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
    )

    assert TimelineEvent.objects.filter(
        user=user,
        event_type=TimelineEvent.EventType.PROFILE_CREATED,
    ).exists()
