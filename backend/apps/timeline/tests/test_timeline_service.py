import pytest

from apps.timeline.models import TimelineEvent
from apps.timeline.services import TimelineService
from apps.users.models import User
from common.events import GoalCreatedEvent


@pytest.mark.django_db
def test_timeline_service_record_creates_event():
    user = User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
    )

    event = TimelineService.record(
        user=user,
        actor=user,
        event_type=TimelineEvent.EventType.SYSTEM,
        title="Тестовое событие",
        description="Описание события",
        payload={"source": "test"},
    )

    assert event.user == user
    assert event.actor == user
    assert event.event_type == TimelineEvent.EventType.SYSTEM
    assert event.title == "Тестовое событие"
    assert event.description == "Описание события"
    assert event.payload == {"source": "test"}
    assert event.occurred_at is not None


@pytest.mark.django_db
def test_timeline_service_record_domain_event_creates_timeline_event():
    user = User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
    )

    domain_event = GoalCreatedEvent(
        user=user,
        actor=user,
        title="Создана цель",
        description="Набрать 75 кг",
        payload={
            "goal_uuid": "test-goal-uuid",
            "category": "health",
        },
    )

    event = TimelineService.record_domain_event(domain_event)

    assert event.user == user
    assert event.actor == user
    assert event.event_type == "goal.created"
    assert event.title == "Создана цель"
    assert event.description == "Набрать 75 кг"
    assert event.payload == {
        "goal_uuid": "test-goal-uuid",
        "category": "health",
    }
    assert event.occurred_at is not None
