from django.shortcuts import render


def product_detail_page(request, slug):
    return render(request, "products/product_detail.html", {"slug": slug})
