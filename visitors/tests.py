from django.test import TestCase
from django.urls import reverse
from park.models import Activity, Attraction, Facility
from visitors.models import Enquiry


class PublicAndEnquiryTests(TestCase):
    def setUp(self):
        self.facility = Facility.objects.create(name='Restroom', description='Clean')
        self.attraction = Attraction.objects.create(name='Lake', description='Scenic')
        self.activity = Activity.objects.create(name='Boating', description='Fun')

    def test_public_pages_return_200(self):
        urls = [
            reverse('park:home'),
            reverse('park:facility_list'),
            reverse('park:facility_detail', args=[self.facility.pk]),
            reverse('park:attraction_list'),
            reverse('park:attraction_detail', args=[self.attraction.pk]),
            reverse('park:activity_list'),
            reverse('park:activity_detail', args=[self.activity.pk]),
            reverse('park:services'),
            reverse('visitors:enquiry_create'),
        ]
        for url in urls:
            self.assertEqual(self.client.get(url).status_code, 200)

    def test_enquiry_submission(self):
        resp = self.client.post(
            reverse('visitors:enquiry_create'),
            {
                'name': 'Anita',
                'email': 'anita@example.com',
                'phone': '9999999999',
                'subject': 'Timings',
                'message': 'What time does boating start?',
            },
        )
        self.assertEqual(resp.status_code, 302)
        self.assertTrue(Enquiry.objects.filter(name='Anita').exists())
