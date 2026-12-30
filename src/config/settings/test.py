from .base import *

DEBUG = False
ALLOWED_HOSTS = ["testserver"]

# Not admin@example.com: pytest-django already uses that for admin_client.
ADMIN_EMAIL = "owner@example.com"
ADMIN_PASSWORD = "test-only-password"

INSTALLED_APPS += ["zeal"]
MIDDLEWARE += ["zeal.middleware.zeal_middleware"]
