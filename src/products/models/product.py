from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models
from django.utils.text import Truncator, slugify

from products.identifiers import PUBLIC_ID_LENGTH, clean_name, generate_public_id
from products.models.category import Category
from products.models.tag import Tag

# Names can be 200 characters; this keeps the links short.
SLUG_NAME_LENGTH = 80


class Product(models.Model):
    public_id = models.CharField(
        max_length=PUBLIC_ID_LENGTH,
        unique=True,
        default=generate_public_id,
        editable=False,
    )
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(
        max_digits=10, decimal_places=2, validators=[MinValueValidator(0)]
    )
    stock = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(
        default=False, help_text="Needs at least one category."
    )
    categories = models.ManyToManyField(Category, blank=True, related_name="products")
    tags = models.ManyToManyField(Tag, blank=True, related_name="products")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        editable=False,
        related_name="+",
    )
    updated_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        editable=False,
        related_name="+",
    )

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(price__gte=0), name="product_price_not_negative"
            )
        ]

    def __str__(self):
        return Truncator(self.name).chars(40)

    def clean(self):
        self.name = clean_name(self.name)

    @property
    def slug(self) -> str:
        name = slugify(self.name, allow_unicode=True)[:SLUG_NAME_LENGTH]
        return f"{name}-{self.public_id}" if name else self.public_id
