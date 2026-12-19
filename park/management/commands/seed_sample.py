from datetime import timedelta
from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from django.utils import timezone
from accounts.models import Profile
from park.models import Activity, Attraction, Event, Facility, ParkInfo
from visitors.models import Enquiry


class Command(BaseCommand):
    help = 'Seed sample data: 1 admin, 1 visitor, 5 activities, 5 attractions, 3 facilities.'

    def handle(self, *args, **options):
        ParkInfo.get_solo()

        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@speropark.example.com', 'admin123')

        visitor, created = User.objects.get_or_create(
            username='visitor1',
            defaults={'first_name': 'Rahul Sharma', 'email': 'visitor1@example.com'},
        )
        if created:
            visitor.set_password('pass123')
            visitor.save()
            Profile.objects.get_or_create(user=visitor, defaults={'phone': '9876543210'})

        for i in range(1, 4):
            Facility.objects.get_or_create(
                name=f'Park Facility {i}',
                defaults={'description': f'Clean and accessible park facility #{i}.'},
            )

        for i in range(1, 6):
            Attraction.objects.get_or_create(
                name=f'Spero Attraction {i}',
                defaults={'description': f'Scenic attraction #{i} inside Spero Park.', 'location_note': f'Zone {i}'},
            )

        for i, (name, price) in enumerate(
            [
                ('Paddle Boating', 'Rs. 100'),
                ('Nature Cycling', 'Rs. 80'),
                ('Morning Bird Walk', 'Free'),
                ('Botanical Tour', 'Rs. 50'),
                ('Yoga Lawn', 'Free'),
            ],
            start=1,
        ):
            Activity.objects.get_or_create(
                name=name,
                defaults={
                    'description': f'Safe and guided {name.lower()} experience.',
                    'timing': '7:00 AM - 6:00 PM',
                    'price': price,
                    'age_limit': 'All ages' if i % 2 else '8+ years',
                },
            )

        Event.objects.get_or_create(
            title='Weekend Nature Walk',
            defaults={'description': 'Join our Sunday morning guided nature walk.', 'date': timezone.localdate() + timedelta(days=5)},
        )

        if not Enquiry.objects.exists():
            Enquiry.objects.create(
                name='Anita',
                email='anita@example.com',
                phone='9999999999',
                subject='Group Visit',
                message='Can we book for 20 students?',
            )

        self.stdout.write(self.style.SUCCESS('Sample data seeded successfully.'))
