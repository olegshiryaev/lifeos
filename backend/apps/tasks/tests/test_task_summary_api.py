from datetime import timedelta

import pytest
from django.urls import reverse
from django.utils import timezone

from apps.tasks.models import Task
from apps.users.models import User


@pytest.fixture
def user():
    return User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
    )


@pytest.mark.django_db
def test_task_summary_returns_user_counts(client, user):
    current_date = timezone.localdate()

    Task.objects.create(
        user=user,
        title="Inbox",
        status=Task.Status.INBOX,
    )
    Task.objects.create(
        user=user,
        title="Today",
        status=Task.Status.TODAY,
        due_date=current_date,
    )
    Task.objects.create(
        user=user,
        title="Overdue",
        status=Task.Status.PLANNED,
        due_date=current_date - timedelta(days=1),
    )
    Task.objects.create(
        user=user,
        title="Completed",
        status=Task.Status.COMPLETED,
        completed_at=timezone.now(),
    )

    client.force_login(user)

    response = client.get(reverse("tasks:task-summary"))

    assert response.status_code == 200
    assert response.json() == {
        "inbox": 1,
        "today": 1,
        "overdue": 1,
        "completed_today": 1,
    }


@pytest.mark.django_db
def test_today_endpoint_groups_tasks(client, user):
    current_date = timezone.localdate()

    Task.objects.create(
        user=user,
        title="Overdue",
        due_date=current_date - timedelta(days=1),
    )
    Task.objects.create(
        user=user,
        title="Today",
        status=Task.Status.TODAY,
        due_date=current_date,
    )
    Task.objects.create(
        user=user,
        title="Completed Today",
        status=Task.Status.COMPLETED,
        completed_at=timezone.now(),
    )

    client.force_login(user)

    response = client.get(reverse("tasks:task-today"))

    assert response.status_code == 200

    data = response.json()

    assert [item["title"] for item in data["overdue"]] == ["Overdue"]
    assert [item["title"] for item in data["tasks"]] == ["Today"]
    assert [item["title"] for item in data["completed"]] == ["Completed Today"]
    assert data["focus"] is None


@pytest.mark.django_db
def test_upcoming_endpoint_groups_by_date(client, user):
    current_date = timezone.localdate()
    first_date = current_date + timedelta(days=1)
    second_date = current_date + timedelta(days=2)

    Task.objects.create(
        user=user,
        title="Tomorrow",
        status=Task.Status.PLANNED,
        due_date=first_date,
    )
    Task.objects.create(
        user=user,
        title="Later",
        status=Task.Status.PLANNED,
        due_date=second_date,
    )

    client.force_login(user)

    response = client.get(
        reverse("tasks:task-upcoming"),
        data={"days": 14},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["days"][0]["date"] == first_date.isoformat()
    assert data["days"][0]["tasks"][0]["title"] == "Tomorrow"
    assert data["days"][1]["date"] == second_date.isoformat()
    assert data["days"][1]["tasks"][0]["title"] == "Later"
