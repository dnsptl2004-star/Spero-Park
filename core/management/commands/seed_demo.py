"""Management command to seed demo data for Spero Park Connect."""
import io
import random
from datetime import timedelta
from PIL import Image, ImageDraw
from django.contrib.auth.models import Group, User
from django.core.files.base import ContentFile
from django.core.management import call_command
from django.core.management.base import BaseCommand
from django.utils import timezone
from core.models import SiteSetting
from park.models import (
    Activity,
    Attraction,
    Event,
    FAQ,
    Facility,
    GalleryAlbum,
    GalleryImage,
    Notice,
    Trail,
    VisitorService,
)
from visitors.models import Enquiry, Feedback, VisitBooking


def _make_placeholder_image(label, color=(30, 107, 58)):
    """Generate a simple PNG image in memory using Pillow."""
    img = Image.new('RGB', (640, 400), color=color)
    draw = ImageDraw.Draw(img)
    draw.rectangle([20, 20, 620, 380], outline=(255, 255, 255), width=3)
    draw.text((40, 185), label[:35], fill=(255, 255, 255))
    buf = io.BytesIO()
    img.save(buf, format='PNG')
    return ContentFile(buf.getvalue(), name=f'{label.lower().replace(" ", "_")}.png')


class Command(BaseCommand):
    help = 'Seed demo users, park content, enquiries, bookings, and feedback.'

    def handle(self, *args, **options):
        call_command('setup_roles')
        SiteSetting.get_solo()

        admin_g = Group.objects.get(name='Admin')
        staff_g = Group.objects.get(name='Staff')
        visitor_g = Group.objects.get(name='Visitor')

        # 1 Admin, 2 Staff, 3 Visitors
        users_spec = [
            ('admin_demo', 'admin@speropark.example.com', admin_g, True, True),
            ('staff1_demo', 'staff1@speropark.example.com', staff_g, True, False),
            ('staff2_demo', 'staff2@speropark.example.com', staff_g, True, False),
            ('visitor1_demo', 'visitor1@speropark.example.com', visitor_g, False, False),
            ('visitor2_demo', 'visitor2@speropark.example.com', visitor_g, False, False),
            ('visitor3_demo', 'visitor3@speropark.example.com', visitor_g, False, False),
        ]
        visitors = []
        for uname, email, grp, is_staff, is_super in users_spec:
            u, created = User.objects.get_or_create(
                username=uname,
                defaults={'email': email, 'is_staff': is_staff, 'is_superuser': is_super},
            )
            if created:
                u.set_password('Demo@12345')
                u.save()
            u.groups.add(grp)
            if grp == visitor_g:
                visitors.append(u)

        # 8 Facilities
        for i in range(1, 9):
            cat = ['restroom', 'parking', 'food', 'medical', 'other'][i % 5]
            Facility.objects.get_or_create(
                name=f'Park Facility {i}',
                defaults={
                    'category': cat,
                    'description': f'Clean and accessible park facility #{i} for visitors.',
                    'location_note': f'Zone {i}',
                },
            )

        # 8 Attractions
        for i in range(1, 9):
            cat = ['garden', 'lake', 'viewpoint', 'heritage', 'kids'][i % 5]
            att, created = Attraction.objects.get_or_create(
                name=f'Spero Attraction {i}',
                defaults={
                    'category': cat,
                    'description': f'Scenic {cat} attraction #{i} inside Spero Park.',
                },
            )
            if created and not att.image:
                att.image.save(f'attraction_{i}.png', _make_placeholder_image(f'Attraction {i}'), save=True)

        # 6 Activities
        activities = []
        for i, name in enumerate(['Paddle Boating', 'Nature Cycling', 'Morning Bird Walk', 'Botanical Tour', 'Yoga Lawn', 'Kids Zip Line'], start=1):
            act, _ = Activity.objects.get_or_create(
                name=name,
                defaults={
                    'timing': '7:00 AM – 6:00 PM',
                    'age_limit': 'All ages' if i % 2 else '8+ years',
                    'fee_info': 'Free' if i % 2 else 'Nominal counter fee',
                    'description': f'Guided and safe {name.lower()} experience at Spero Park.',
                },
            )
            activities.append(act)

        # Visitor Services & Trails
        VisitorService.objects.get_or_create(
            title='Daily Guided Nature Tours',
            defaults={'service_type': 'guided_tour', 'description': 'Free 45-minute tours at 8 AM and 4 PM.', 'contact_info': 'Visitor Desk'},
        )
        VisitorService.objects.get_or_create(
            title='Lost & Found Desk',
            defaults={'service_type': 'lost_found', 'description': 'Located at the Main Gate security office.', 'contact_info': '+91 98765 43210'},
        )
        Trail.objects.get_or_create(
            name='Emerald Lake Loop',
            defaults={'length_km': 2.50, 'difficulty': 'easy', 'description': 'Paved lakeside walking and cycling loop.'},
        )
        Trail.objects.get_or_create(
            name='Ridge Viewpoint Trail',
            defaults={'length_km': 4.80, 'difficulty': 'moderate', 'description': 'Forest trail leading to the eastern ridge.'},
        )

        # Gallery Album
        album, created = GalleryAlbum.objects.get_or_create(
            title='Spring in Spero Park',
            defaults={'description': 'Highlights from around the park.'},
        )
        if created:
            for i in range(1, 4):
                gi = GalleryImage(album=album, caption=f'Park View {i}')
                gi.image.save(f'gallery_{i}.png', _make_placeholder_image(f'Gallery {i}', (46, 139, 87)), save=True)

        # 5 Events
        now = timezone.now()
        for i in range(1, 6):
            Event.objects.get_or_create(
                title=f'Community Park Event {i}',
                defaults={
                    'event_date': now + timedelta(days=i * 3),
                    'venue': f'Lawn {i}',
                    'description': f'Join us for Community Park Event {i} with family-friendly activities.',
                },
            )

        # 5 Notices
        today = timezone.localdate()
        for i in range(1, 6):
            Notice.objects.get_or_create(
                title=f'Park Notice {i}',
                defaults={
                    'notice_type': ['info', 'maintenance', 'weather', 'closure'][i % 4],
                    'message': f'Important visitor update #{i}. Please follow park signage.',
                    'expiry_date': today + timedelta(days=14),
                },
            )

        # 10 FAQs
        for i in range(1, 11):
            FAQ.objects.get_or_create(
                question=f'Frequently Asked Question {i}?',
                defaults={'answer': f'Here is the helpful answer for question {i} at Spero Park.', 'order': i},
            )

        # 15 Enquiries
        if Enquiry.objects.count() < 15:
            statuses = ['new', 'in_progress', 'closed']
            for i in range(1, 16):
                Enquiry.objects.create(
                    name=f'Guest {i}',
                    email=f'guest{i}@example.com',
                    subject=f'Park Enquiry #{i}',
                    message=f'Hello, I would like information about visit timings and group entry #{i}.',
                    status=statuses[i % 3],
                )

        # 20 Bookings
        if VisitBooking.objects.count() < 20:
            for i in range(1, 21):
                v_date = today - timedelta(days=(i % 6)) if i <= 10 else today + timedelta(days=(i % 7))
                VisitBooking.objects.create(
                    user=visitors[i % len(visitors)],
                    visitor_name=f'Visitor {i}',
                    visitor_email=f'visitor{i}@example.com',
                    visit_date=v_date,
                    group_size=random.randint(1, 6),
                    activity_interest=activities[i % len(activities)],
                    checked_in=(i % 2 == 0 and v_date <= today),
                )

        # Feedback
        if Feedback.objects.count() < 5:
            for i in range(1, 6):
                Feedback.objects.create(
                    visitor_name=f'Happy Visitor {i}',
                    rating=5 if i % 2 else 4,
                    comment=f'Wonderful clean park and friendly staff! Visit #{i}.',
                )

        self.stdout.write(self.style.SUCCESS('Demo data seeded successfully.'))
