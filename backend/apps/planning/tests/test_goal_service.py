import pytest

from apps.planning.models import Goal
from apps.planning.services import GoalService
from apps.timeline.models import TimelineEvent
from apps.users.models import User


@pytest.mark.django_db
def test_goal_service_create_goal_creates_goal_and_timeline_event():
    user = User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
    )

    goal = GoalService.create_goal(
        user=user,
        title="Набрать 75 кг",
        description="Цель по телу",
        category=Goal.Category.HEALTH,
    )

    assert goal.user == user
    assert goal.title == "Набрать 75 кг"
    assert goal.description == "Цель по телу"
    assert goal.category == Goal.Category.HEALTH
    assert goal.status == Goal.Status.ACTIVE

    event = TimelineEvent.objects.get(
        user=user,
        event_type=TimelineEvent.EventType.GOAL_CREATED,
        payload__goal_uuid=str(goal.uuid),
    )

    assert event.actor == user
    assert event.title == "Создана цель"
    assert event.description == goal.title
    assert event.payload["category"] == Goal.Category.HEALTH


@pytest.mark.django_db
def test_goal_service_update_goal_to_completed_sets_completed_at_and_records_event():
    user = User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
    )
    goal = Goal.objects.create(
        user=user,
        title="Купить квартиру",
        category=Goal.Category.FINANCE,
    )

    updated_goal = GoalService.update_goal(
        goal=goal,
        actor=user,
        status=Goal.Status.COMPLETED,
    )

    assert updated_goal.status == Goal.Status.COMPLETED
    assert updated_goal.completed_at is not None

    event = TimelineEvent.objects.get(
        user=user,
        event_type=TimelineEvent.EventType.GOAL_COMPLETED,
        payload__goal_uuid=str(goal.uuid),
    )

    assert event.actor == user
    assert event.title == "Цель завершена"
    assert event.description == goal.title
    assert event.payload["category"] == Goal.Category.FINANCE
