import pytest
from django.urls import reverse
from django.utils import timezone

from apps.tasks.models import Task
from apps.users.models import User


@pytest.mark.django_db
def test_home_today_contains_current_user_task_count(client):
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
    current_date = timezone.localdate()

    Task.objects.create(
        user=user,
        title="Моя задача на сегодня",
        status=Task.Status.TODAY,
        due_date=current_date,
    )
    Task.objects.create(
        user=other_user,
        title="Чужая задача на сегодня",
        status=Task.Status.TODAY,
        due_date=current_date,
    )
    Task.objects.create(
        user=user,
        title="Завершённая задача",
        status=Task.Status.COMPLETED,
        due_date=current_date,
        completed_at=timezone.now(),
    )

    client.force_login(user)

    response = client.get(reverse("home:home"))

    assert response.status_code == 200
    assert response.json()["today"]["tasks"] == 1
