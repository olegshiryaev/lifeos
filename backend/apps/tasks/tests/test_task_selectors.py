from datetime import date, timedelta

import pytest

from apps.tasks.models import Task
from apps.tasks.selectors import TaskSelector
from apps.users.models import User


@pytest.mark.django_db
def test_task_selectors_isolate_users():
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

    Task.objects.create(
        user=user,
        title="Моя задача",
    )
    Task.objects.create(
        user=other_user,
        title="Чужая задача",
    )

    assert list(
        TaskSelector.for_user(user).values_list(
            "title",
            flat=True,
        )
    ) == ["Моя задача"]


@pytest.mark.django_db
def test_overdue_selector_excludes_completed_tasks():
    user = User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
    )
    current_date = date(2026, 7, 10)

    Task.objects.create(
        user=user,
        title="Просроченная",
        due_date=current_date - timedelta(days=1),
    )
    Task.objects.create(
        user=user,
        title="Завершённая",
        status=Task.Status.COMPLETED,
        due_date=current_date - timedelta(days=2),
    )

    titles = list(
        TaskSelector.overdue_for_user(
            user,
            current_date=current_date,
        ).values_list(
            "title",
            flat=True,
        )
    )

    assert titles == ["Просроченная"]
