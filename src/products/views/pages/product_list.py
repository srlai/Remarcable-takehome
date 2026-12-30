from django.shortcuts import render

from products.models import Category, Tag


def product_list_page(request):
    return render(
        request,
        "products/product_list.html",
        {
            "categories": Category.objects.order_by("name"),
            "tags": Tag.objects.order_by("name"),
        },
    )
