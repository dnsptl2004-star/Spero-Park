from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from visitors.models import Enquiry


class AdminDashboardTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
        self.enquiry = Enquiry.objects.create(
            name='Guest', email='g@example.com', subject='Test', message='Hello'
        )

    def test_dashboard_requires_login_and_works(self):
        self.assertEqual(self.client.get(reverse('accounts:dashboard')).status_code, 302)
        self.client.force_login(self.admin)
        self.assertEqual(self.client.get(reverse('accounts:dashboard')).status_code, 200)

    def test_enquiry_mark_replied_and_delete(self):
        self.client.force_login(self.admin)
        self.client.post(reverse('accounts:enquiry_mark', args=[self.enquiry.pk, 'replied']))
        self.enquiry.refresh_from_db()
        self.assertEqual(self.enquiry.status, 'replied')

        self.client.post(reverse('accounts:enquiry_delete', args=[self.enquiry.pk]))
        self.assertFalse(Enquiry.objects.filter(pk=self.enquiry.pk).exists())
