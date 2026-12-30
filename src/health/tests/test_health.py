from unittest.mock import patch

import pytest
from django.db import OperationalError
from django.urls import reverse

pytestmark = pytest.mark.django_db


def test_health_is_ok_when_the_database_responds(client):
    response = client.get(reverse("health"))

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "up"}


def test_health_is_degraded_when_the_database_is_unreachable(client):
    with patch("health.services.connection.cursor", side_effect=OperationalError):
        response = client.get(reverse("health"))

    assert response.status_code == 503
    assert response.json() == {"status": "degraded", "database": "down"}
