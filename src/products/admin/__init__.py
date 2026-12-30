# Django only loads this file, so an admin class missing here never shows up.
from products.admin.category import CategoryAdmin
from products.admin.product import ProductAdmin
from products.admin.tag import TagAdmin

__all__ = ["CategoryAdmin", "ProductAdmin", "TagAdmin"]
