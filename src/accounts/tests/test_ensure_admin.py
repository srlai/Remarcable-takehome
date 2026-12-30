import pytest
from django.contrib.auth import authenticate, get_user_model
from django.core.management import call_command

pytestmark = pytest.mark.django_db


def test_creates_an_admin_who_can_log_in(settings):
    call_command("ensure_admin")

    user = authenticate(username=settings.ADMIN_EMAIL, password=settings.ADMIN_PASSWORD)
    assert user is not None
    assert user.is_staff and user.is_superuser


def test_keeps_a_changed_password_on_restart(settings):
    call_command("ensure_admin")
    user = get_user_model().objects.get()
    user.set_password("changed-password")
    user.save()

    call_command("ensure_admin")

    assert authenticate(username=settings.ADMIN_EMAIL, password="changed-password")


def test_skips_when_no_password_is_set(settings):
    settings.ADMIN_PASSWORD = None

    call_command("ensure_admin")

    assert not get_user_model().objects.exists()
