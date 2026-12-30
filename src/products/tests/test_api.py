import pytest

from golden_data.dataset import PRODUCTS
from products.models import Product, Tag

pytestmark = pytest.mark.usefixtures("golden_data")

LIST = "/api/v0/products/"
NUMBERS = {row.public_id: row.number for row in PRODUCTS}


def numbers(response):
    return sorted(NUMBERS[p["public_id"]] for p in response.json()["results"])


def test_lists_active_products_to_anyone_in_pages_of_20(client):
    first, second = client.get(LIST), client.get(LIST, {"page": 2})

    assert first.json()["count"] == 34
    assert len(numbers(first)) == 20
    assert sorted(numbers(first) + numbers(second)) == list(range(1, 35))


@pytest.mark.parametrize(
    ("query", "expected"),
    [
        ("search=cotton", [1, 2, 6, 9, 26]),
        ("search=cotton+shirt", [1, 2, 9]),
        ("category=home", [14, 23, 24, 25, 26, 27, 28, 29, 32, 33]),
        (
            "category=shoes&category=sports-outdoors",
            [7, 10, 11, 12, 13, 14, 30, 31, 32, 33, 34],
        ),
        ("tag=50-off&tag=50-off-2", [8, 17, 19, 31, 33]),
        ("search=cotton&category=clothing", [1, 2, 6, 9]),
        ("search=cotton&category=clothing&tag=best-seller", [1]),
        ("category=seasonal", []),
    ],
)
def test_search_and_filters_combine(client, query, expected):
    assert numbers(client.get(f"{LIST}?{query}")) == expected


@pytest.mark.parametrize(
    ("ordering", "key"),
    [
        ("name", lambda row: (row.name, -row.number)),
        ("price", lambda row: (float(row.price), -row.number)),
        ("-price", lambda row: (-float(row.price), -row.number)),
        ("stock", lambda row: (row.stock, -row.number)),
    ],
)
def test_sorting_keeps_ties_in_order_across_pages(client, ordering, key):
    pages = [client.get(LIST, {"ordering": ordering, "page": n}) for n in (1, 2)]
    results = [p["public_id"] for page in pages for p in page.json()["results"]]

    active = [row for row in PRODUCTS if row.is_active]
    assert results == [row.public_id for row in sorted(active, key=key)]


def test_product_shows_its_details_but_not_its_internal_id(client):
    product = client.get(f"{LIST}blue-cotton-shirt-vvVJbUuPkqJ8/").json()

    assert product == {
        "public_id": "vvVJbUuPkqJ8",
        "slug": "blue-cotton-shirt-vvVJbUuPkqJ8",
        "name": "Blue Cotton Shirt",
        "description": "A classic everyday shirt.",
        "price": "29.99",
        "stock": 120,
        "categories": [{"name": "Clothing", "slug": "clothing"}],
        "tags": [
            {"name": "Best Seller", "slug": "best-seller"},
            {"name": "Cotton", "slug": "cotton"},
        ],
    }
    # The last product edited, so it also comes first in the list.
    assert client.get(LIST).json()["results"][0] == product


def test_old_links_still_work_after_a_rename(client):
    product = Product.objects.get(public_id="vvVJbUuPkqJ8")
    old_slug = product.slug
    product.name = "Navy Shirt"
    product.save()

    assert client.get(f"{LIST}{old_slug}/").json()["name"] == "Navy Shirt"


def test_inactive_products_are_not_found(client):
    inactive = Product.objects.filter(is_active=False).first()

    assert client.get(f"{LIST}{inactive.slug}/").status_code == 404


def test_categories_and_tags_are_returned_all_at_once(client):
    for n in range(20):
        Tag.objects.create(name=f"Extra {n}")

    assert len(client.get("/api/v0/categories/").json()) == 7
    assert len(client.get("/api/v0/tags/").json()) == 35


def test_product_detail_page_loads_the_product_from_the_api(client):
    slug = "blue-cotton-shirt-vvVJbUuPkqJ8"

    html = client.get(f"/products/{slug}/").content.decode()

    assert f'data-api="{LIST}{slug}/"' in html
