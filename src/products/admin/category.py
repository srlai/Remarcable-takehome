from django.contrib import admin
from django.urls import reverse
from django.utils.html import format_html

from products.models import Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "slug"]
    readonly_fields = ["slug"]
    search_fields = ["name"]
    ordering = ["name"]

    def get_deleted_objects(self, objs, request):
        """Block deleting a category in use, and list the products using it."""
        to_delete, counts, perms_needed, protected = super().get_deleted_objects(
            objs, request
        )
        in_use = Product.objects.filter(categories__in=objs).distinct()
        links = [
            format_html(
                '<a href="{}">{}</a>',
                reverse("admin:products_product_change", args=[product.pk]),
                product,
            )
            for product in in_use
        ]
        return to_delete, counts, perms_needed, [*protected, *links]
