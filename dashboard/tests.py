"""Tests for role permissions, check-in flow, and reports."""
from django.contrib.auth.models import Group, User
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from visitors.models import VisitBooking


class PortalPermissionsAndFlowTests(TestCase):
    def setUp(self):
        call_command('setup_roles')
        self.admin = User.objects.create_user('adm', 'adm@example.com', 'Demo@12345')
        self.admin.groups.add(Group.objects.get(name='Admin'))

        self.staff = User.objects.create_user('stf', 'stf@example.com', 'Demo@12345')
        self.staff.groups.add(Group.objects.get(name='Staff'))

        self.visitor = User.objects.create_user('vis', 'vis@example.com', 'Demo@12345')
        self.visitor.groups.add(Group.objects.get(name='Visitor'))

        self.booking = VisitBooking.objects.create(
            visitor_name='Gate Guest',
            visitor_email='gate@example.com',
            visit_date=timezone.localdate(),
            group_size=3,
        )

    def test_visitor_blocked_from_staff_portal(self):
        self.client.force_login(self.visitor)
        resp = self.client.get(reverse('dashboard:home'))
        self.assertEqual(resp.status_code, 403)

    def test_staff_allowed_portal_but_blocked_from_admin_pages(self):
        self.client.force_login(self.staff)
        self.assertEqual(self.client.get(reverse('dashboard:home')).status_code, 200)
        self.assertEqual(self.client.get(reverse('dashboard:site_settings')).status_code, 403)
        self.assertEqual(self.client.get(reverse('dashboard:audit_log')).status_code, 403)

    def test_staff_checkin_flow(self):
        self.client.force_login(self.staff)
        resp = self.client.post(reverse('dashboard:booking_checkin', args=[self.booking.pk]))
        self.assertEqual(resp.status_code, 302)
        self.booking.refresh_from_db()
        self.assertTrue(self.booking.checked_in)

    def test_admin_reports_and_csv_export(self):
        self.client.force_login(self.admin)
        resp = self.client.get(reverse('dashboard:reports'))
        self.assertEqual(resp.status_code, 200)
        csv_resp = self.client.get(reverse('dashboard:reports_export_csv'))
        self.assertEqual(csv_resp.status_code, 200)
        self.assertIn('text/csv', csv_resp['Content-Type'])
        self.assertIn(self.booking.booking_code, csv_resp.content.decode('utf-8'))
