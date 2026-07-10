import pytest
from django.urls import reverse

from apps.users.models import User


@pytest.mark.django_db
def test_session_returns_anonymous_state(client):
    response = client.get(reverse("users:session"))

    assert response.status_code == 200
    assert response.json() == {
        "authenticated": False,
        "user": None,
    }


@pytest.mark.django_db
def test_user_can_login_with_email(client):
    user = User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
        first_name="Олег",
    )

    response = client.post(
        reverse("users:login"),
        data={
            "email": "oleg@example.com",
            "password": "test-password",
        },
        content_type="application/json",
    )

    assert response.status_code == 200
    assert response.json()["authenticated"] is True
    assert response.json()["user"]["uuid"] == str(user.uuid)
    assert response.json()["user"]["display_name"] == "Олег"


@pytest.mark.django_db
def test_login_rejects_invalid_credentials(client):
    User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
    )

    response = client.post(
        reverse("users:login"),
        data={
            "email": "oleg@example.com",
            "password": "wrong-password",
        },
        content_type="application/json",
    )

    assert response.status_code == 400


@pytest.mark.django_db
def test_authenticated_user_can_logout(client):
    user = User.objects.create_user(
        username="oleg",
        email="oleg@example.com",
        password="test-password",
    )
    client.force_login(user)

    response = client.post(reverse("users:logout"))

    assert response.status_code == 204

    session_response = client.get(reverse("users:session"))

    assert session_response.json() == {
        "authenticated": False,
        "user": None,
    }
