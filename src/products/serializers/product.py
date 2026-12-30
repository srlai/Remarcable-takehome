from rest_framework import serializers

from products.models import Product
from products.serializers.category import CategorySerializer
from products.serializers.tag import TagSerializer


class ProductSerializer(serializers.ModelSerializer):
    categories = CategorySerializer(many=True)
    tags = TagSerializer(many=True)

    class Meta:
        model = Product
        fields = [
            "public_id",
            "slug",
            "name",
            "description",
            "price",
            "stock",
            "categories",
            "tags",
        ]
