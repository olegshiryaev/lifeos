import pytest
from django.urls import reverse

from apps.users.models import Profile, User


@pytest.mark.django_db
def test_profile_created_automatically_for_new_user():
    user = User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
    )

    assert Profile.objects.filter(user=user).exists()


@pytest.mark.django_db
def test_profile_api_requires_authentication(client):
    response = client.get(reverse("users:profile"))

    assert response.status_code == 403


@pytest.mark.django_db
def test_authenticated_user_can_get_profile(client):
    user = User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
    )
    client.force_login(user)

    response = client.get(reverse("users:profile"))

    assert response.status_code == 200
    assert response.json()["user"]["email"] == "oleg@example.com"


@pytest.mark.django_db
def test_authenticated_user_can_update_profile(client):
    user = User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
    )
    client.force_login(user)

    response = client.patch(
        reverse("users:profile"),
        data={
            "display_name": "Олег",
            "timezone": "Europe/Moscow",
            "language": "ru",
            "measurement_system": "metric",
            "height_cm": 175,
        },
        content_type="application/json",
    )

    assert response.status_code == 200

    user.profile.refresh_from_db()

    assert user.profile.display_name == "Олег"
    assert user.profile.height_cm == 175
