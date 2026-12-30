import secrets

from django.utils.text import slugify

# Digits and letters in both cases, minus the look-alikes 0, O, I and l. There is
# no dash, so the ID can be split off the end of a product slug.
PUBLIC_ID_ALPHABET = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
PUBLIC_ID_LENGTH = 12


def generate_public_id() -> str:
    return "".join(secrets.choice(PUBLIC_ID_ALPHABET) for _ in range(PUBLIC_ID_LENGTH))


def clean_name(name: str) -> str:
    return " ".join(name.split())


def unique_slug(model, name: str) -> str:
    base = slugify(name, allow_unicode=True) or model._meta.model_name
    slug = base
    number = 2
    while model.objects.filter(slug=slug).exists():
        slug = f"{base}-{number}"
        number += 1
    return slug
