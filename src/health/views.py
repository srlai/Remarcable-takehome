from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.decorators import (
    api_view,
    authentication_classes,
)
from rest_framework.request import Request
from rest_framework.response import Response

from health.services import HealthStatus, get_health


@extend_schema(tags=["Health"], responses={200: HealthStatus, 503: HealthStatus})
@api_view(["GET"])
# Checking a login reads the session from the database, which may be what is down.
@authentication_classes([])
def health_check(request: Request) -> Response:
    """Report whether the database is up."""
    health = get_health()
    code = (
        status.HTTP_200_OK
        if health.status == "ok"
        else status.HTTP_503_SERVICE_UNAVAILABLE
    )
    return Response(health.model_dump(), status=code)
