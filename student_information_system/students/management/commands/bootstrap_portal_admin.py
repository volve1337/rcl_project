import os

from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import make_password
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    help = 'Create the initial Render portal administrator from environment variables.'

    def handle(self, *args, **options):
        username = os.environ.get('PORTAL_ADMIN_USERNAME')
        password = os.environ.get('PORTAL_ADMIN_PASSWORD')
        if not username and not password:
            return
        if not username or not password:
            raise CommandError('Set both PORTAL_ADMIN_USERNAME and PORTAL_ADMIN_PASSWORD.')

        user_model = get_user_model()
        if user_model.objects.filter(username=username).exists():
            return
        try:
            validate_password(password, user_model(username=username))
        except ValidationError as error:
            raise CommandError(' '.join(error.messages)) from error

        user_model.objects.get_or_create(
            username=username,
            defaults={
                'password': make_password(password),
                'is_staff': True,
                'is_superuser': True,
            },
        )
