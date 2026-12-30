from django.contrib import admin
from django.urls import include, path, re_path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

from health.views import health_check
from products.views.pages import product_detail_page, product_list_page

urlpatterns = [
    # Before "admin/", whose catch-all would answer this URL with a 404.
    path("admin/golden-data/", include("golden_data.urls")),
    path("admin/", admin.site.urls),
    path("health/", health_check, name="health"),
    path("products/", product_list_page, name="product-list-page"),
    # The same characters the API accepts, which includes letters like 日本.
    re_path(
        r"^products/(?P<slug>[^/.]+)/$", product_detail_page, name="product-detail-page"
    ),
    path("api/v0/", include("products.urls")),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="docs"),
]
