from django_filters import rest_framework as filters
from rest_framework.filters import OrderingFilter

from products.models import Category, Tag


class ProductFilter(filters.FilterSet):
    # Our page only offers one category at a time. The API accepts several, so we
    # can offer that later without changing it.
    category = filters.ModelMultipleChoiceFilter(
        field_name="categories__slug",
        to_field_name="slug",
        queryset=Category.objects.all(),
        label="Category slug. Repeat it to match any of several.",
    )
    tag = filters.ModelMultipleChoiceFilter(
        field_name="tags__slug",
        to_field_name="slug",
        queryset=Tag.objects.all(),
        label="Tag slug. Repeat it to match any of several.",
    )


class StableOrderingFilter(OrderingFilter):
    """Breaks ties, so equal prices can't repeat or go missing between pages."""

    def get_ordering(self, request, queryset, view):
        ordering = super().get_ordering(request, queryset, view)
        return ordering and [*ordering, "-pk"]
