import pytest
from django.contrib.auth import authenticate, get_user_model
from django.db import IntegrityError
from django.urls import reverse

pytestmark = pytest.mark.django_db

User = get_user_model()
PASSWORD = "a-long-test-password"


def test_logs_in_with_email_in_any_case():
    user = User.objects.create_user("roy@example.com", PASSWORD)

    assert authenticate(username="Roy@Example.com", password=PASSWORD) == user


def test_rejects_the_same_email_in_a_different_case():
    User.objects.create_user("roy@example.com", PASSWORD)

    with pytest.raises(IntegrityError):
        User.objects.create_user("Roy@example.com", PASSWORD)


def test_requires_an_email():
    with pytest.raises(ValueError, match="email is required"):
        User.objects.create_user("", PASSWORD)


def test_admin_can_add_and_edit_a_user(admin_client):
    response = admin_client.post(
        reverse("admin:accounts_user_add"),
        {
            "email": "new@example.com",
            "usable_password": "true",
            "password1": PASSWORD,
            "password2": PASSWORD,
        },
    )

    assert response.status_code == 302
    new_user = User.objects.get(email="new@example.com")
    assert new_user.check_password(PASSWORD)
    for url in (
        reverse("admin:accounts_user_changelist") + "?q=new",
        reverse("admin:accounts_user_change", args=[new_user.pk]),
    ):
        assert admin_client.get(url).status_code == 200
