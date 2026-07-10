import pytest

from apps.tasks.models import Task
from apps.users.models import User


@pytest.mark.django_db
def test_task_defaults_to_inbox_and_medium_priority():
    user = User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
    )

    task = Task.objects.create(
        user=user,
        title="Первая задача",
    )

    assert task.status == Task.Status.INBOX
    assert task.priority == Task.Priority.MEDIUM
    assert task.completed_at is None
