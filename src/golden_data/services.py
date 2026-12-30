from datetime import UTC, datetime, timedelta

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.exceptions import ImproperlyConfigured
from django.core.management import call_command
from django.db import transaction

from golden_data.dataset import CATEGORIES, PRODUCTS, RENAMED_CATEGORY, TAGS
from products.models import Category, Product, Tag

STAFF_EMAIL = "staff@example.com"
FIRST_DAY = datetime(2026, 1, 1, 9, tzinfo=UTC)


def reset_database():
    """Empty every table, then load the golden data. Returns the new admin."""
    if not settings.ADMIN_EMAIL or not settings.ADMIN_PASSWORD:
        raise ImproperlyConfigured("Set ADMIN_EMAIL and ADMIN_PASSWORD in .env first.")

    with transaction.atomic():
        call_command("flush", interactive=False, verbosity=0)
        call_command("ensure_admin", verbosity=0)
        admin = get_user_model().objects.get(email__iexact=settings.ADMIN_EMAIL)
        load_golden_data(admin)
    return admin


def load_golden_data(admin) -> None:
    # Has no password, so nobody can log in as this user.
    staff = get_user_model().objects.create_user(STAFF_EMAIL, is_staff=True)
    creators = {"admin": admin, "staff": staff, None: None}

    categories = {name: Category.objects.create(name=name) for name in CATEGORIES}
    old_name, new_name = RENAMED_CATEGORY
    renamed = categories.pop(old_name)
    renamed.name = new_name
    renamed.save()
    categories[new_name] = renamed
    tags = {name: Tag.objects.create(name=name) for name in TAGS}

    for row in PRODUCTS:
        product = Product.objects.create(
            public_id=row.public_id,
            name=row.name,
            description=row.description,
            price=row.price,
            stock=row.stock,
            is_active=row.is_active,
            created_by=creators[row.creator],
            updated_by=admin,
        )
        product.categories.add(*[categories[name] for name in row.categories])
        product.tags.add(*[tags[name] for name in row.tags])

        # The oldest product is also the last one edited, so sorting by
        # "updated" gives a different order from sorting by "created".
        created = FIRST_DAY + timedelta(days=row.number)
        updated = created + timedelta(days=len(PRODUCTS) if row.number == 1 else 0)
        # An update() skips auto_now, which would overwrite these with today.
        Product.objects.filter(pk=product.pk).update(
            created_at=created, updated_at=updated
        )
