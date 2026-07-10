from datetime import timedelta

import pytest
from django.urls import reverse
from django.utils import timezone

from apps.tasks.models import Task
from apps.timeline.models import TimelineEvent
from apps.users.models import User


@pytest.fixture
def user():
    return User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
    )


@pytest.fixture
def other_user():
    return User.objects.create_user(
        username="alex",
        email="alex@example.com",
        password="test-password",
    )


@pytest.mark.django_db
def test_task_list_requires_authentication(client):
    response = client.get(reverse("tasks:task-list"))

    assert response.status_code == 403


@pytest.mark.django_db
def test_user_can_create_task(client, user):
    client.force_login(user)

    response = client.post(
        reverse("tasks:task-list"),
        data={
            "title": "Подготовить Tasks API",
            "priority": Task.Priority.HIGH,
        },
        content_type="application/json",
    )

    assert response.status_code == 201
    assert response.json()["status"] == Task.Status.INBOX
    assert response.json()["priority"] == Task.Priority.HIGH

    task = Task.objects.get(
        user=user,
        title="Подготовить Tasks API",
    )

    assert TimelineEvent.objects.filter(
        user=user,
        event_type="task.created",
        payload__task_uuid=str(task.uuid),
    ).exists()


@pytest.mark.django_db
def test_user_sees_only_own_tasks(
    client,
    user,
    other_user,
):
    Task.objects.create(
        user=user,
        title="Моя задача",
    )
    Task.objects.create(
        user=other_user,
        title="Чужая задача",
    )
    client.force_login(user)

    response = client.get(reverse("tasks:task-list"))

    assert response.status_code == 200

    titles = [item["title"] for item in response.json()["results"]]

    assert "Моя задача" in titles
    assert "Чужая задача" not in titles


@pytest.mark.django_db
def test_task_filter_by_status(client, user):
    Task.objects.create(
        user=user,
        title="Inbox",
        status=Task.Status.INBOX,
    )
    Task.objects.create(
        user=user,
        title="Today",
        status=Task.Status.TODAY,
        due_date=timezone.localdate(),
    )
    client.force_login(user)

    response = client.get(
        reverse("tasks:task-list"),
        data={"status": Task.Status.TODAY},
    )

    assert response.status_code == 200
    assert [item["title"] for item in response.json()["results"]] == ["Today"]


@pytest.mark.django_db
def test_user_cannot_access_other_user_task(
    client,
    user,
    other_user,
):
    task = Task.objects.create(
        user=other_user,
        title="Чужая задача",
    )
    client.force_login(user)

    response = client.get(
        reverse(
            "tasks:task-detail",
            kwargs={"uuid": task.uuid},
        )
    )

    assert response.status_code == 404


@pytest.mark.django_db
def test_user_can_complete_task(client, user):
    task = Task.objects.create(
        user=user,
        title="Завершить задачу",
    )
    client.force_login(user)

    response = client.post(
        reverse(
            "tasks:task-complete",
            kwargs={"uuid": task.uuid},
        ),
        data={},
        content_type="application/json",
    )

    assert response.status_code == 200

    task.refresh_from_db()

    assert task.status == Task.Status.COMPLETED
    assert task.completed_at is not None
    assert (
        TimelineEvent.objects.filter(
            user=user,
            event_type="task.completed",
            payload__task_uuid=str(task.uuid),
        ).count()
        == 1
    )


@pytest.mark.django_db
def test_complete_action_is_idempotent(client, user):
    task = Task.objects.create(
        user=user,
        title="Завершить один раз",
    )
    client.force_login(user)
    url = reverse(
        "tasks:task-complete",
        kwargs={"uuid": task.uuid},
    )

    first_response = client.post(
        url,
        data={},
        content_type="application/json",
    )
    second_response = client.post(
        url,
        data={},
        content_type="application/json",
    )

    assert first_response.status_code == 200
    assert second_response.status_code == 200
    assert (
        TimelineEvent.objects.filter(
            user=user,
            event_type="task.completed",
            payload__task_uuid=str(task.uuid),
        ).count()
        == 1
    )


@pytest.mark.django_db
def test_user_can_reopen_completed_task(client, user):
    task = Task.objects.create(
        user=user,
        title="Переоткрыть задачу",
        status=Task.Status.COMPLETED,
        completed_at=timezone.now(),
    )
    client.force_login(user)

    response = client.post(
        reverse(
            "tasks:task-reopen",
            kwargs={"uuid": task.uuid},
        ),
        data={"status": Task.Status.TODAY},
        content_type="application/json",
    )

    assert response.status_code == 200

    task.refresh_from_db()

    assert task.status == Task.Status.TODAY
    assert task.completed_at is None


@pytest.mark.django_db
def test_user_can_move_task_to_today(client, user):
    task = Task.objects.create(
        user=user,
        title="Сделать сегодня",
    )
    client.force_login(user)

    response = client.post(
        reverse(
            "tasks:task-move-to-today",
            kwargs={"uuid": task.uuid},
        ),
        data={},
        content_type="application/json",
    )

    assert response.status_code == 200

    task.refresh_from_db()

    assert task.status == Task.Status.TODAY
    assert task.due_date == timezone.localdate()


@pytest.mark.django_db
def test_user_can_move_task_to_tomorrow(client, user):
    task = Task.objects.create(
        user=user,
        title="Сделать завтра",
        status=Task.Status.TODAY,
        due_date=timezone.localdate(),
    )
    client.force_login(user)

    response = client.post(
        reverse(
            "tasks:task-move-to-tomorrow",
            kwargs={"uuid": task.uuid},
        ),
        data={},
        content_type="application/json",
    )

    assert response.status_code == 200

    task.refresh_from_db()

    assert task.status == Task.Status.PLANNED
    assert task.due_date == (timezone.localdate() + timedelta(days=1))


@pytest.mark.django_db
def test_user_can_cancel_task(client, user):
    task = Task.objects.create(
        user=user,
        title="Отменить задачу",
    )
    client.force_login(user)

    response = client.post(
        reverse(
            "tasks:task-cancel",
            kwargs={"uuid": task.uuid},
        ),
        data={},
        content_type="application/json",
    )

    assert response.status_code == 200

    task.refresh_from_db()

    assert task.status == Task.Status.CANCELLED
    assert task.completed_at is None


@pytest.mark.django_db
def test_user_can_delete_task(client, user):
    task = Task.objects.create(
        user=user,
        title="Удалить задачу",
    )
    task_uuid = str(task.uuid)
    client.force_login(user)

    response = client.delete(
        reverse(
            "tasks:task-detail",
            kwargs={"uuid": task.uuid},
        )
    )

    assert response.status_code == 204
    assert not Task.objects.filter(uuid=task_uuid).exists()
    assert TimelineEvent.objects.filter(
        user=user,
        event_type="task.deleted",
        payload__task_uuid=task_uuid,
    ).exists()
