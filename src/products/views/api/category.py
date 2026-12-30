from drf_spectacular.utils import extend_schema
from rest_framework.mixins import ListModelMixin
from rest_framework.viewsets import GenericViewSet

from products.models import Category
from products.serializers import CategorySerializer
from products.views.api.mixins import NoPaginationMixin


@extend_schema(tags=["Products"], description="All categories, A to Z.")
class CategoryViewSet(NoPaginationMixin, ListModelMixin, GenericViewSet):
    serializer_class = CategorySerializer
    queryset = Category.objects.order_by("name")
