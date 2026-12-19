from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from park.models import Activity, Attraction, Facility, ParkInfo
from visitors.models import Enquiry


class Command(BaseCommand):
    help = 'Seed simple sample records for Spero Park Connect.'

    def handle(self, *args, **options):
        ParkInfo.get_solo()

        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@speropark.example.com', 'admin123')

        Facility.objects.get_or_create(
            name='Main Gate Restrooms',
            defaults={'description': 'Clean accessible restrooms near the main entrance.'},
        )
        Facility.objects.get_or_create(
            name='Visitor Parking',
            defaults={'description': 'Spacious parking for cars, bikes, and school buses.'},
        )

        Attraction.objects.get_or_create(
            name='Botanical Garden',
            defaults={'description': 'Lush garden with native trees and seasonal flowers.', 'location_note': 'North Zone'},
        )
        Attraction.objects.get_or_create(
            name='Emerald Lake',
            defaults={'description': 'Scenic lake with walking path and shaded benches.', 'location_note': 'Central Zone'},
        )

        Activity.objects.get_or_create(
            name='Paddle Boating',
            defaults={'description': 'Enjoy calm lake views on two-seater paddle boats.', 'timing': '8:00 AM - 5:30 PM', 'price': 'Rs. 100', 'age_limit': '8+ years'},
        )
        Activity.objects.get_or_create(
            name='Morning Nature Walk',
            defaults={'description': 'Guided morning walk along the wooded trail.', 'timing': '6:30 AM - 8:00 AM', 'price': 'Free', 'age_limit': 'All ages'},
        )

        if not Enquiry.objects.exists():
            Enquiry.objects.create(
                name='Rahul Sharma',
                email='rahul@example.com',
                phone='9876543210',
                subject='School Trip Enquiry',
                message='We would like to visit with 30 students next Friday.',
            )

        self.stdout.write(self.style.SUCCESS('Sample records seeded successfully.'))
