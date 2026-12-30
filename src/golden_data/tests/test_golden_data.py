import pytest
from django.contrib.auth import get_user_model
from django.db.models import Count, Q
from django.urls import reverse

from products.models import Category, Product, Tag

User = get_user_model()
RESET = "/admin/golden-data/reset/"


def test_every_product_follows_the_product_rules(golden_data):
    assert Product.objects.count() == 40
    assert Category.objects.count() == 7
    assert Tag.objects.count() == 15
    for label in [*Category.objects.all(), *Tag.objects.all()]:
        label.full_clean()
    for product in Product.objects.all():
        product.full_clean()
    assert not Product.objects.filter(is_active=True, categories=None).exists()


def test_covers_the_cases_we_agreed(golden_data):
    active = Product.objects.filter(is_active=True)
    inactive = Product.objects.filter(is_active=False)
    categories = Category.objects.annotate(
        used=Count("products"),
        used_by_active=Count("products", filter=Q(products__is_active=True)),
    )

    first, second = Product.objects.filter(name="Blue Cotton Shirt")
    assert first.public_id.lower() == second.public_id.lower()
    assert categories.filter(used=0).exists()
    assert categories.filter(used__gt=0, used_by_active=0).exists()
    assert Category.objects.get(name="Home & Living").slug == "home"
    assert Tag.objects.filter(products=None).exists()
    assert set(
        Tag.objects.filter(name__endswith="Off").values_list("slug", flat=True)
    ) == {"50-off", "50-off-2"}
    assert inactive.filter(categories=None).exists()
    assert inactive.exclude(categories=None).exists()
    assert active.filter(tags=None).exists()
    assert active.filter(stock=0).exists()
    assert active.filter(price=0).exists()
    assert active.filter(created_by=None).exists()
    assert active.filter(created_by__is_superuser=False).exists()
    assert max(len(product.name) for product in active) == 200
    assert active.count() > 20
    assert Product.objects.latest("updated_at") == Product.objects.earliest(
        "created_at"
    )


@pytest.mark.django_db(transaction=True)
def test_reset_replaces_everything_and_keeps_you_logged_in(admin_client):
    Product.objects.create(name="Mine", price=1)

    admin_client.get(RESET)
    assert Product.objects.get().name == "Mine"

    response = admin_client.post(RESET, follow=True)

    assert response.redirect_chain == [(reverse("admin:index"), 302)]
    assert response.context["user"].email == "owner@example.com"
    assert set(User.objects.values_list("email", flat=True)) == {
        "owner@example.com",
        "staff@example.com",
    }
    assert Product.objects.count() == 40
    assert not Product.objects.filter(name="Mine").exists()


@pytest.mark.django_db(transaction=True)
def test_failed_reset_keeps_the_old_data(admin_client, monkeypatch):
    Product.objects.create(name="Mine", price=1)
    monkeypatch.setattr("golden_data.services.PRODUCTS", ["broken"])

    with pytest.raises(AttributeError):
        admin_client.post(RESET)

    assert Product.objects.get().name == "Mine"
    assert User.objects.get().email == "admin@example.com"


@pytest.mark.django_db
def test_only_superusers_can_reset(client):
    client.force_login(User.objects.create_user("staff@example.com", is_staff=True))
    Product.objects.create(name="Mine", price=1)

    assert RESET not in client.get(reverse("admin:index")).content.decode()
    assert client.post(RESET).status_code == 403
    assert Product.objects.get().name == "Mine"
