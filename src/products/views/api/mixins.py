class NoPaginationMixin:
    """Returns the whole list at once, for short lists such as filter options."""

    pagination_class = None
