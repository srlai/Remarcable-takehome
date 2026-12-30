from django.contrib import admin

from products.models import Tag


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ["name", "slug"]
    readonly_fields = ["slug"]
    search_fields = ["name"]
    ordering = ["name"]

    def get_readonly_fields(self, request, obj=None):
        """Lock the name once created: a rename would relabel every product."""
        return ["name", "slug"] if obj else ["slug"]
