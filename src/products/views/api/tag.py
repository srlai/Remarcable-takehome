from drf_spectacular.utils import extend_schema
from rest_framework.mixins import ListModelMixin
from rest_framework.viewsets import GenericViewSet

from products.models import Tag
from products.serializers import TagSerializer
from products.views.api.mixins import NoPaginationMixin


@extend_schema(tags=["Products"], description="All tags, A to Z.")
class TagViewSet(NoPaginationMixin, ListModelMixin, GenericViewSet):
    serializer_class = TagSerializer
    queryset = Tag.objects.order_by("name")
