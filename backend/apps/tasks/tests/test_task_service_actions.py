from datetime import date

import pytest
from django.utils import timezone

from apps.tasks.models import Task
from apps.tasks.services import TaskService
from apps.timeline.models import TimelineEvent
from apps.users.models import User


@pytest.mark.django_db
def test_reopen_task_clears_completed_at():
    user = User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
    )
    task = Task.objects.create(
        user=user,
        title="Переоткрыть",
        status=Task.Status.COMPLETED,
        completed_at=timezone.now(),
    )

    TaskService.reopen_task(
        task=task,
        actor=user,
        status=Task.Status.INBOX,
    )

    assert task.status == Task.Status.INBOX
    assert task.completed_at is None


@pytest.mark.django_db
def test_completed_task_cannot_move_to_today():
    user = User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
    )
    task = Task.objects.create(
        user=user,
        title="Завершённая",
        status=Task.Status.COMPLETED,
        completed_at=timezone.now(),
    )

    with pytest.raises(
        ValueError,
        match="Completed task must be reopened first.",
    ):
        TaskService.move_to_today(
            task=task,
            actor=user,
            current_date=date(2026, 7, 10),
        )


@pytest.mark.django_db
def test_delete_task_records_event_after_deletion():
    user = User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
    )
    task = Task.objects.create(
        user=user,
        title="Удалить",
    )
    task_uuid = str(task.uuid)

    TaskService.delete_task(
        task=task,
        actor=user,
    )

    assert TimelineEvent.objects.filter(
        user=user,
        event_type="task.deleted",
        payload__task_uuid=task_uuid,
    ).exists()
