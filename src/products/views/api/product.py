from django.db.models import Prefetch
from django.shortcuts import get_object_or_404
from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import OpenApiParameter, extend_schema, extend_schema_view
from rest_framework.filters import SearchFilter
from rest_framework.viewsets import ReadOnlyModelViewSet

from products.filters import ProductFilter, StableOrderingFilter
from products.models import Category, Product, Tag
from products.serializers import ProductSerializer


@extend_schema(tags=["Products"])
@extend_schema_view(
    retrieve=extend_schema(
        parameters=[
            OpenApiParameter(
                "slug",
                str,
                OpenApiParameter.PATH,
                description="The product's slug. Only the public ID at the end is used.",
            )
        ]
    )
)
class ProductViewSet(ReadOnlyModelViewSet):
    serializer_class = ProductSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, StableOrderingFilter]
    filterset_class = ProductFilter
    search_fields = ["name", "description"]
    ordering_fields = ["name", "price", "stock"]
    lookup_field = "slug"
    queryset = (
        Product.objects.filter(is_active=True)
        .prefetch_related(
            Prefetch("categories", Category.objects.order_by("name")),
            Prefetch("tags", Tag.objects.order_by("name")),
        )
        .order_by("-updated_at", "-pk")
    )

    def get_object(self):
        public_id = self.kwargs["slug"].rpartition("-")[2]
        return get_object_or_404(self.get_queryset(), public_id=public_id)
