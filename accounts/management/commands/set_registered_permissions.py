from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Set permissions for Registered Users group'

    def handle(self, *args, **options):
        group, created = Group.objects.get_or_create(
            name='Registered Users'
        )

        required_permissions = []

        permissions = [
            ('accommodations', 'view_accommodation'),
            ('producers', 'view_producer'),
            ('destinations', 'view_destination'),
            ('community', 'view_travelstory'),
        ]

        for app_label, codename in permissions:
            permission = Permission.objects.get(
                content_type__app_label=app_label,
                codename=codename
            )
            required_permissions.append(permission)

        group.permissions.set(required_permissions)

        self.stdout.write(
            self.style.SUCCESS(
                'Registered Users permissions updated successfully.'
            )
        )