import pytest
from django.urls import reverse

from apps.planning.models import Goal
from apps.timeline.models import TimelineEvent
from apps.users.models import User


@pytest.mark.django_db
def test_goal_list_requires_authentication(client):
    response = client.get(reverse("planning:goal-list"))

    assert response.status_code == 403


@pytest.mark.django_db
def test_user_can_create_goal(client):
    user = User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
    )
    client.force_login(user)

    response = client.post(
        reverse("planning:goal-list"),
        data={
            "title": "Набрать 75 кг",
            "description": "Цель по рекомпозиции тела",
            "category": Goal.Category.HEALTH,
            "deadline": "2026-12-01",
        },
        content_type="application/json",
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Набрать 75 кг"

    goal = Goal.objects.get(user=user, title="Набрать 75 кг")

    assert goal.category == Goal.Category.HEALTH

    assert TimelineEvent.objects.filter(
        user=user,
        title="Создана цель",
        payload__goal_uuid=str(goal.uuid),
    ).exists()


@pytest.mark.django_db
def test_user_sees_only_own_goals(client):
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

    Goal.objects.create(user=user, title="Моя цель")
    Goal.objects.create(user=other_user, title="Чужая цель")

    client.force_login(user)

    response = client.get(reverse("planning:goal-list"))

    assert response.status_code == 200

    titles = [item["title"] for item in response.json()["results"]]

    assert "Моя цель" in titles
    assert "Чужая цель" not in titles


@pytest.mark.django_db
def test_user_can_complete_goal(client):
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

    client.force_login(user)

    response = client.patch(
        reverse("planning:goal-detail", kwargs={"uuid": goal.uuid}),
        data={
            "status": Goal.Status.COMPLETED,
        },
        content_type="application/json",
    )

    assert response.status_code == 200

    goal.refresh_from_db()

    assert goal.status == Goal.Status.COMPLETED
    assert goal.completed_at is not None

    assert TimelineEvent.objects.filter(
        user=user,
        title="Цель завершена",
        payload__goal_uuid=str(goal.uuid),
    ).exists()


@pytest.mark.django_db
def test_user_cannot_access_other_user_goal(client):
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
    other_goal = Goal.objects.create(
        user=other_user,
        title="Чужая цель",
    )

    client.force_login(user)

    response = client.get(
        reverse("planning:goal-detail", kwargs={"uuid": other_goal.uuid})
    )

    assert response.status_code == 404
