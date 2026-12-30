import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse

from products.models import Category, Product, Tag

pytestmark = pytest.mark.django_db

User = get_user_model()


def test_public_id_is_only_shown_once_saved(admin_client):
    product = Product.objects.create(name="Shirt", price=1)
    add = reverse("admin:products_product_add")
    change = reverse("admin:products_product_change", args=[product.pk])

    assert "Public id" not in admin_client.get(add).content.decode()
    assert product.public_id in admin_client.get(change).content.decode()


@pytest.mark.parametrize("search", ["SHIRT", "cotton", "cotton shirt"])
def test_search_covers_name_and_description(admin_client, search):
    shirt = Product.objects.create(name="Blue Shirt", description="Cotton", price=1)
    Product.objects.create(name="Hat", description="Wool", price=1)

    response = admin_client.get(
        reverse("admin:products_product_changelist"), {"q": search}
    )

    assert list(response.context["cl"].queryset) == [shirt]


def test_long_names_are_shortened_with_the_full_one_on_hover(admin_client):
    product = Product.objects.create(name="a" * 200, price=1)

    html = admin_client.get(
        reverse("admin:products_product_changelist")
    ).content.decode()

    assert str(product) == "a" * 39 + "…"
    assert f'<span title="{product.name}">{product}</span>' in html


def test_list_starts_with_the_most_recently_updated(admin_client):
    older, newer = [Product.objects.create(name=n, price=1) for n in ("A", "B")]
    older.save()

    response = admin_client.get(reverse("admin:products_product_changelist"))

    assert list(response.context["cl"].queryset) == [older, newer]


def test_only_inactive_products_can_have_no_category(admin_client):
    url = reverse("admin:products_product_add")
    # Browsers leave an unticked checkbox out of the form data.
    draft = {"name": "Shirt", "price": "19.99", "stock": 5}

    response = admin_client.post(url, draft | {"is_active": "on"})
    assert "Add at least one category" in response.content.decode()
    assert not Product.objects.exists()

    admin_client.post(url, draft)
    assert Product.objects.get().is_active is False


def test_active_product_cannot_lose_its_last_category(admin_client):
    category = Category.objects.create(name="Clothing")
    product = Product.objects.create(name="Shirt", price=1)
    url = reverse("admin:products_product_change", args=[product.pk])
    data = {"name": "Shirt", "price": "1", "stock": 0, "is_active": "on"}

    admin_client.post(url, data | {"categories": [category.pk]})
    product.refresh_from_db()
    assert product.is_active is True

    admin_client.post(url, data)
    assert product.categories.get() == category


def test_deleting_a_used_category_shows_the_products_using_it(admin_client):
    category = Category.objects.create(name="Clothing")
    product = Product.objects.create(name="Blue Shirt", price=1)
    product.categories.add(category)
    single = reverse("admin:products_category_delete", args=[category.pk])
    bulk = reverse("admin:products_category_changelist")
    selected = {"action": "delete_selected", "_selected_action": [category.pk]}

    for url, data in ((single, {"post": "yes"}), (bulk, selected | {"post": "yes"})):
        assert "Blue Shirt" in admin_client.post(url, data).content.decode()
        assert Category.objects.filter(pk=category.pk).exists()

    product.categories.clear()
    admin_client.post(single, {"post": "yes"})
    assert not Category.objects.exists()


def test_categories_and_tags_can_be_added_and_removed(admin_client):
    product = Product.objects.create(name="Shirt", price=1)
    clothing, summer = [Category.objects.create(name=n) for n in ("Clothing", "Summer")]
    sale, new = [Tag.objects.create(name=n) for n in ("Sale", "New")]
    url = reverse("admin:products_product_change", args=[product.pk])
    data = {"name": "Shirt", "price": "1", "stock": 0, "is_active": "on"}

    admin_client.post(
        url, data | {"categories": [clothing.pk, summer.pk], "tags": [sale.pk]}
    )
    assert set(product.categories.all()) == {clothing, summer}
    assert set(product.tags.all()) == {sale}

    admin_client.post(url, data | {"categories": [summer.pk], "tags": [new.pk]})
    assert set(product.categories.all()) == {summer}
    assert set(product.tags.all()) == {new}


@pytest.mark.parametrize(
    ("model", "expected"), [(Category, "Clearance"), (Tag, "Sale")]
)
def test_categories_can_be_renamed_but_tags_cannot(admin_client, model, expected):
    label = model.objects.create(name="Sale")

    url = reverse(f"admin:products_{model._meta.model_name}_change", args=[label.pk])
    admin_client.post(url, {"name": "Clearance"})

    label.refresh_from_db()
    assert (label.name, label.slug) == (expected, "sale")


def test_admin_records_who_created_and_updated_a_product(client):
    maker = User.objects.create_superuser("maker@example.com")
    editor = User.objects.create_superuser("editor@example.com")
    data = {"name": "Shirt", "price": "19.99", "stock": 5}

    client.force_login(maker)
    client.post(reverse("admin:products_product_add"), data)
    product = Product.objects.get()
    assert (product.created_by, product.updated_by) == (maker, maker)

    client.force_login(editor)
    client.post(reverse("admin:products_product_change", args=[product.pk]), data)
    product.refresh_from_db()
    assert (product.created_by, product.updated_by) == (maker, editor)
