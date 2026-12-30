import pytest
from django.http import JsonResponse
from django.urls import path
from zeal import NPlusOneError

from products.models import Category, Product


def product_categories(request):
    return JsonResponse(
        {p.name: [c.name for c in p.categories.all()] for p in Product.objects.all()}
    )


urlpatterns = [path("product-categories/", product_categories)]


@pytest.mark.django_db
@pytest.mark.urls(__name__)
def test_a_request_with_an_n_plus_one_fails_the_test(client):
    shirts = Category.objects.create(name="Shirts")
    for name in ("Blue", "Red", "Green"):
        product = Product.objects.create(name=name, description="", price=1, stock=1)
        product.categories.add(shirts)

    with pytest.raises(NPlusOneError, match="products.Product.categories"):
        client.get("/product-categories/")
