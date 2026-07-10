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
def test_patch_cannot_complete_task(client, user):
    task = Task.objects.create(
        user=user,
        title="Нельзя завершить через PATCH",
    )
    client.force_login(user)

    response = client.patch(
        reverse(
            "tasks:task-detail",
            kwargs={"uuid": task.uuid},
        ),
        data={"status": Task.Status.COMPLETED},
        content_type="application/json",
    )

    assert response.status_code == 400
    assert response.json()["status"] == ["Используйте отдельное доменное действие."]


@pytest.mark.django_db
def test_patch_cannot_cancel_task(client, user):
    task = Task.objects.create(
        user=user,
        title="Нельзя отменить через PATCH",
    )
    client.force_login(user)

    response = client.patch(
        reverse(
            "tasks:task-detail",
            kwargs={"uuid": task.uuid},
        ),
        data={"status": Task.Status.CANCELLED},
        content_type="application/json",
    )

    assert response.status_code == 400


@pytest.mark.django_db
def test_reopen_action_clears_completed_at(client, user):
    task = Task.objects.create(
        user=user,
        title="Переоткрыть",
        status=Task.Status.COMPLETED,
        completed_at=timezone.now(),
    )
    client.force_login(user)

    response = client.post(
        reverse(
            "tasks:task-reopen",
            kwargs={"uuid": task.uuid},
        ),
        data={"status": Task.Status.INBOX},
        content_type="application/json",
    )

    assert response.status_code == 200

    task.refresh_from_db()

    assert task.status == Task.Status.INBOX
    assert task.completed_at is None
