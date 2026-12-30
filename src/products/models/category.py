from django.db import models
from django.db.models.functions import Lower

from products.identifiers import clean_name, unique_slug


class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(
        max_length=120, unique=True, allow_unicode=True, editable=False
    )

    class Meta:
        verbose_name_plural = "categories"
        constraints = [
            models.UniqueConstraint(
                Lower("name"),
                name="category_name_ci_unique",
                violation_error_message="A category with this name already exists.",
            )
        ]

    def __str__(self):
        return self.name

    def clean(self):
        self.name = clean_name(self.name)

    def save(self, *args, **kwargs):
        self.name = clean_name(self.name)
        if not self.slug:
            self.slug = unique_slug(Category, self.name)
        super().save(*args, **kwargs)
