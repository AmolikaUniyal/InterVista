import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse


pytestmark = pytest.mark.django_db


def test_register_returns_tokens_and_user(api_client):
    response = api_client.post(
        reverse("authentication:register"),
        {
            "email": "candidate@example.com",
            "username": "candidate",
            "first_name": "Ada",
            "last_name": "Lovelace",
            "role": "candidate",
            "password": "StrongPass123!",
            "password_confirm": "StrongPass123!",
        },
        format="json",
    )

    assert response.status_code == 201
    assert response.data["access"]
    assert response.data["refresh"]
    assert response.data["user"]["email"] == "candidate@example.com"
    assert get_user_model().objects.filter(email="candidate@example.com").exists()


def test_login_returns_tokens(api_client):
    get_user_model().objects.create_user(
        email="candidate@example.com",
        username="candidate",
        password="StrongPass123!",
    )

    response = api_client.post(
        reverse("authentication:login"),
        {"email": "candidate@example.com", "password": "StrongPass123!"},
        format="json",
    )

    assert response.status_code == 200
    assert response.data["access"]
    assert response.data["user"]["email"] == "candidate@example.com"


def test_profile_requires_authentication(api_client):
    response = api_client.get(reverse("authentication:profile"))

    assert response.status_code == 401


def test_authenticated_user_can_read_profile(api_client):
    user = get_user_model().objects.create_user(
        email="candidate@example.com",
        username="candidate",
        password="StrongPass123!",
    )
    api_client.force_authenticate(user=user)

    response = api_client.get(reverse("authentication:profile"))

    assert response.status_code == 200
    assert response.data["id"] == str(user.id)
    assert response.data["role"] == "candidate"


def test_authenticated_user_can_change_password(api_client):
    user = get_user_model().objects.create_user(
        email="candidate@example.com",
        username="candidate",
        password="StrongPass123!",
    )
    api_client.force_authenticate(user=user)

    response = api_client.post(
        reverse("authentication:change-password"),
        {"current_password": "StrongPass123!", "new_password": "NewStrongPass123!"},
        format="json",
    )

    user.refresh_from_db()
    assert response.status_code == 200
    assert user.check_password("NewStrongPass123!")
