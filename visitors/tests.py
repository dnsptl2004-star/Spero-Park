"""Tests for public pages, forms, booking code uniqueness, and CSV import."""
from datetime import timedelta
from django.contrib.auth.models import User
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from park.models import Activity, Attraction, Facility
from visitors.models import Enquiry, VisitBooking


class PublicPagesAndFormsTests(TestCase):
    def setUp(self):
        self.facility = Facility.objects.create(name='Test Restroom', category='restroom', description='Clean')
        self.attraction = Attraction.objects.create(name='Test Garden', category='garden', description='Green')
        self.activity = Activity.objects.create(name='Test Boating', description='Fun boating')
        self.user = User.objects.create_user('testvisitor', 'test@example.com', 'Demo@12345')

    def test_public_pages_return_200(self):
        urls = [
            reverse('core:home'),
            reverse('core:about'),
            reverse('park:facility_list'),
            reverse('park:attraction_list'),
            reverse('park:attraction_detail', args=[self.attraction.slug]),
            reverse('park:activity_list'),
            reverse('park:activity_detail', args=[self.activity.slug]),
            reverse('park:service_list'),
            reverse('park:event_list'),
            reverse('park:gallery_list'),
            reverse('park:notice_list'),
            reverse('park:trail_list'),
            reverse('park:faq_list'),
            reverse('visitors:enquiry_create'),
            reverse('visitors:feedback_list'),
        ]
        for url in urls:
            resp = self.client.get(url)
            self.assertEqual(resp.status_code, 200, f'Failed on {url}')

    def test_booking_code_uniqueness_and_valid_form(self):
        # Anonymous user should be redirected to login
        anon_resp = self.client.get(reverse('visitors:booking_create'))
        self.assertEqual(anon_resp.status_code, 302)

        self.client.force_login(self.user)
        future_date = timezone.localdate() + timedelta(days=3)
        resp = self.client.post(
            reverse('visitors:booking_create'),
            {
                'visitor_name': 'Alice',
                'visitor_email': 'alice@example.com',
                'visit_date': future_date.isoformat(),
                'group_size': 4,
                'activity_interest': self.activity.pk,
            },
        )
        self.assertEqual(resp.status_code, 302)
        b1 = VisitBooking.objects.get(visitor_name='Alice')
        b2 = VisitBooking.objects.create(
            visitor_name='Bob',
            visitor_email='bob@example.com',
            visit_date=future_date,
            group_size=2,
        )
        self.assertNotEqual(b1.booking_code, b2.booking_code)

    def test_invalid_past_booking_date_and_honeypot(self):
        self.client.force_login(self.user)
        past_date = timezone.localdate() - timedelta(days=2)
        resp = self.client.post(
            reverse('visitors:booking_create'),
            {
                'visitor_name': 'Past User',
                'visitor_email': 'past@example.com',
                'visit_date': past_date.isoformat(),
                'group_size': 2,
            },
        )
        self.assertEqual(resp.status_code, 200)
        self.assertFalse(VisitBooking.objects.filter(visitor_name='Past User').exists())

        # Honeypot spam check on enquiry
        self.client.post(
            reverse('visitors:enquiry_create'),
            {
                'name': 'Bot',
                'email': 'bot@example.com',
                'subject': 'Spam',
                'message': 'Buy now',
                'website': 'http://spam.example.com',
            },
        )
        self.assertFalse(Enquiry.objects.filter(name='Bot').exists())

    def test_csv_import_command(self):
        call_command('import_content', 'facilities', 'data/samples/facilities_sample.csv', '--dry-run')
        self.assertFalse(Facility.objects.filter(name='Sample North Gate Restrooms').exists())
        call_command('import_content', 'facilities', 'data/samples/facilities_sample.csv')
        self.assertTrue(Facility.objects.filter(name='Sample North Gate Restrooms').exists())
