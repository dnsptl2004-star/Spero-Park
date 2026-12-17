"""Management command to create Admin, Staff, and Visitor groups with permissions."""
from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Create Admin, Staff, and Visitor user groups with role permissions.'

    def handle(self, *args, **options):
        admin_group, _ = Group.objects.get_or_create(name='Admin')
        staff_group, _ = Group.objects.get_or_create(name='Staff')
        visitor_group, _ = Group.objects.get_or_create(name='Visitor')

        # Admin gets all permissions across core, park, visitors, accounts
        all_perms = Permission.objects.filter(
            content_type__app_label__in=['core', 'park', 'visitors', 'accounts']
        )
        admin_group.permissions.set(all_perms)

        # Staff can view/change enquiries and bookings (reply + check-in) and view park content
        staff_perms = Permission.objects.filter(
            content_type__app_label__in=['park', 'visitors'],
            codename__regex=r'^(view_|change_enquiry|change_visitbooking)',
        )
        staff_group.permissions.set(staff_perms)

        # Visitor has no backend portal permissions
        visitor_group.permissions.clear()

        self.stdout.write(self.style.SUCCESS('Groups Admin, Staff, and Visitor configured.'))
