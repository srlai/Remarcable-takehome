from django import forms
from django.contrib import admin
from django.utils.html import format_html

from products.models import Product


class ProductForm(forms.ModelForm):
    def clean(self):
        data = super().clean()
        if data.get("is_active") and "categories" in data and not data["categories"]:
            self.add_error(
                "categories",
                "Add at least one category before making this product active.",
            )
        return data


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    form = ProductForm
    list_display = [
        "short_name",
        "category_names",
        "price",
        "stock",
        "is_active",
        "updated_at",
    ]
    list_filter = ["is_active", "categories", "tags"]
    search_fields = ["name", "description", "public_id"]
    sortable_by = ["short_name", "price", "stock", "updated_at"]
    ordering = ["-updated_at"]
    autocomplete_fields = ["categories", "tags"]
    readonly_fields = [
        "public_id",
        "created_at",
        "created_by",
        "updated_at",
        "updated_by",
    ]

    def get_queryset(self, request):
        return super().get_queryset(request).prefetch_related("categories")

    @admin.display(description="name", ordering="name")
    def short_name(self, product):
        return format_html('<span title="{}">{}</span>', product.name, product)

    @admin.display(description="categories")
    def category_names(self, product):
        return ", ".join(category.name for category in product.categories.all())

    def get_readonly_fields(self, request, obj=None):
        """Hide these when creating: the public_id shown would not be the one saved."""
        return self.readonly_fields if obj else []

    def save_model(self, request, obj, form, change):
        if not change:
            obj.created_by = request.user
        obj.updated_by = request.user
        super().save_model(request, obj, form, change)
