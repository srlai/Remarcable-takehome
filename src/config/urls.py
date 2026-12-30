from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

from health.views import health_check

urlpatterns = [
    # Before "admin/", whose catch-all would answer this URL with a 404.
    path("admin/golden-data/", include("golden_data.urls")),
    path("admin/", admin.site.urls),
    path("health/", health_check, name="health"),
    path("api/v0/", include("products.urls")),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="docs"),
]
