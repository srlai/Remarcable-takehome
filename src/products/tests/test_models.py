import pytest
from django.contrib.auth import get_user_model
from django.db import IntegrityError

from products.identifiers import PUBLIC_ID_ALPHABET
from products.models import Category, Product, Tag

pytestmark = pytest.mark.django_db

User = get_user_model()
both_labels = pytest.mark.parametrize("model", [Category, Tag])


@pytest.fixture
def product():
    product = Product.objects.create(name="Shirt", price="19.99")
    product.categories.add(Category.objects.create(name="Clothing"))
    product.tags.add(Tag.objects.create(name="Sale"))
    return product


def test_new_products_start_inactive():
    assert Product.objects.create(name="Shirt", price=1).is_active is False


def test_deleting_a_tag_keeps_the_product(product):
    Tag.objects.all().delete()

    assert Product.objects.filter(pk=product.pk).exists()
    assert not product.tags.exists()


def test_deleting_a_product_keeps_its_labels(product):
    product.delete()

    assert Category.objects.filter(name="Clothing").exists()
    assert Tag.objects.filter(name="Sale").exists()


def test_deleting_the_creator_keeps_the_product():
    user = User.objects.create_user("maker@example.com")
    product = Product.objects.create(name="Shirt", price=1, created_by=user)

    user.delete()

    product.refresh_from_db()
    assert product.created_by is None


@both_labels
def test_names_are_unique_in_any_case(model):
    model.objects.create(name="Sale")

    with pytest.raises(IntegrityError):
        model.objects.create(name="sale")


@pytest.mark.parametrize("model", [Category, Product, Tag])
def test_extra_spaces_in_names_are_removed(model):
    item = model(name="  Blue   Shirt ")
    item.clean()

    assert item.name == "Blue Shirt"


@both_labels
def test_clashing_slugs_get_a_number(model):
    slugs = [model.objects.create(name=name).slug for name in ("C", "C++", "C#")]

    assert slugs == ["c", "c-2", "c-3"]


@pytest.mark.parametrize(("name", "slug"), [("日本", "日本"), ("🔥", "tag")])
def test_slugs_handle_names_without_latin_letters(name, slug):
    assert Tag.objects.create(name=name).slug == slug


def test_public_id_is_short_and_different_per_product():
    ids = {Product.objects.create(name="Shirt", price=1).public_id for _ in range(20)}

    assert len(ids) == 20
    assert all(len(i) == 12 and set(i) <= set(PUBLIC_ID_ALPHABET) for i in ids)


def test_public_id_is_case_sensitive():
    Product.objects.create(name="Shirt", price=1, public_id="K7m2Xq9RtW4h")

    assert Product.objects.filter(public_id="K7m2Xq9RtW4h").exists()
    assert not Product.objects.filter(public_id="k7m2xq9rtw4h").exists()


@pytest.mark.parametrize(
    ("name", "slug"),
    [
        ("Blue Cotton Shirt", "blue-cotton-shirt-K7m2Xq9RtW4h"),
        ("🔥", "K7m2Xq9RtW4h"),
        ("a" * 200, "a" * 80 + "-K7m2Xq9RtW4h"),
    ],
)
def test_product_slug_ends_with_the_public_id(name, slug):
    assert Product(name=name, public_id="K7m2Xq9RtW4h").slug == slug


@pytest.mark.parametrize("values", [{"price": -1}, {"price": 1, "stock": -1}])
def test_database_rejects_negative_price_and_stock(values):
    with pytest.raises(IntegrityError):
        Product.objects.create(name="Shirt", **values)
