from typing import Literal

from django.db import DatabaseError, connection
from pydantic import BaseModel


class HealthStatus(BaseModel):
    status: Literal["ok", "degraded"]
    database: Literal["up", "down"]


def get_health() -> HealthStatus:
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
    except DatabaseError:
        return HealthStatus(status="degraded", database="down")
    return HealthStatus(status="ok", database="up")
