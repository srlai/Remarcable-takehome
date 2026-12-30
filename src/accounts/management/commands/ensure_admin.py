from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Create the admin user from ADMIN_EMAIL and ADMIN_PASSWORD if it is missing."

    def handle(self, *args, **options):
        email, password = settings.ADMIN_EMAIL, settings.ADMIN_PASSWORD
        if not email or not password:
            self.stdout.write("ADMIN_EMAIL or ADMIN_PASSWORD not set, skipping admin.")
            return

        User = get_user_model()
        if User.objects.filter(email__iexact=email).exists():
            self.stdout.write(f"Admin {email} already exists.")
            return

        User.objects.create_superuser(email=email, password=password)
        self.stdout.write(f"Created admin {email}.")
