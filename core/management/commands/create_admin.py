import getpass
import os
import sys

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError

User = get_user_model()


class Command(BaseCommand):
    help = "Create a superuser using credentials supplied at runtime."

    def handle(self, *args, **options):
        username = os.environ.get("DJANGO_ADMIN_USERNAME", "admin")
        email = os.environ.get("DJANGO_ADMIN_EMAIL", "")

        if User.objects.filter(username=username).exists():
            self.stdout.write(self.style.WARNING(
                f'Superuser "{username}" already exists. Nothing to do.'
            ))
            return

        password = os.environ.get("DJANGO_ADMIN_PASSWORD")
        if not password and sys.stdin.isatty():
            password = getpass.getpass("Admin password: ")
            confirmation = getpass.getpass("Confirm admin password: ")
            if not password or password != confirmation:
                raise CommandError("The passwords were empty or did not match.")

        if not password:
            self.stdout.write(self.style.WARNING(
                "Skipped admin creation. Set DJANGO_ADMIN_PASSWORD or run interactively."
            ))
            return

        User.objects.create_superuser(
            username=username,
            email=email,
            password=password,
        )
        self.stdout.write(self.style.SUCCESS(
            f'Superuser "{username}" created successfully.'
        ))
