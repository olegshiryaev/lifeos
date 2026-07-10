from datetime import date

import pytest

from apps.tasks.models import Task
from apps.tasks.services import TaskService
from apps.timeline.models import TimelineEvent
from apps.users.models import User


@pytest.mark.django_db
def test_create_task_records_timeline_event():
    user = User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
    )

    task = TaskService.create_task(
        user=user,
        title="Подготовить Tasks backend",
        priority=Task.Priority.HIGH,
    )

    event = TimelineEvent.objects.get(
        user=user,
        event_type="task.created",
        payload__task_uuid=str(task.uuid),
    )

    assert task.status == Task.Status.INBOX
    assert event.title == "Создана задача"
    assert event.payload["priority"] == Task.Priority.HIGH


@pytest.mark.django_db
def test_complete_task_is_idempotent():
    user = User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
    )
    task = Task.objects.create(
        user=user,
        title="Завершить задачу",
    )

    TaskService.complete_task(
        task=task,
        actor=user,
    )
    first_completed_at = task.completed_at

    TaskService.complete_task(
        task=task,
        actor=user,
    )

    assert task.status == Task.Status.COMPLETED
    assert task.completed_at == first_completed_at
    assert (
        TimelineEvent.objects.filter(
            user=user,
            event_type="task.completed",
            payload__task_uuid=str(task.uuid),
        ).count()
        == 1
    )


@pytest.mark.django_db
def test_move_to_today_sets_status_and_due_date():
    user = User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
    )
    task = Task.objects.create(
        user=user,
        title="Задача на сегодня",
    )
    current_date = date(2026, 7, 10)

    TaskService.move_to_today(
        task=task,
        actor=user,
        current_date=current_date,
    )

    assert task.status == Task.Status.TODAY
    assert task.due_date == current_date
