from datetime import timedelta
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from bookings.models import ActivityBooking, TicketBooking
from park.models import Activity


class EndToEndBookingFlowTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
        self.activity = Activity.objects.create(name='Boating', description='Fun', price='Rs. 100')

    def test_register_login_book_my_bookings_admin_confirm(self):
        # 1. Register visitor
        resp = self.client.post(
            reverse('accounts:register'),
            {
                'username': 'newvisitor',
                'full_name': 'New Visitor',
                'email': 'new@example.com',
                'phone': '9876543210',
                'password1': 'pass123',
                'password2': 'pass123',
            },
        )
        self.assertEqual(resp.status_code, 302)
        user = User.objects.get(username='newvisitor')
        self.assertFalse(user.is_staff)

        # 2. Book ticket & activity
        future = (timezone.localdate() + timedelta(days=2)).isoformat()
        self.client.post(reverse('bookings:book_ticket'), {'visit_date': future, 'adults': 2, 'children': 1})
        tb = TicketBooking.objects.get(user=user)
        self.assertEqual(tb.total_price, 250)
        self.assertEqual(tb.status, 'Pending')

        self.client.post(
            reverse('bookings:book_activity'),
            {'activity': self.activity.pk, 'date': future, 'time_slot': '08:00 AM - 10:00 AM', 'people': 3},
        )
        ab = ActivityBooking.objects.get(user=user)
        self.assertEqual(ab.total_price, 300)

        # 3. View My Bookings
        self.assertEqual(self.client.get(reverse('bookings:my_bookings')).status_code, 200)

        # 4. Visitor blocked from Admin Dashboard
        self.assertEqual(self.client.get(reverse('accounts:dashboard')).status_code, 403)

        # 5. Admin confirms booking
        self.client.force_login(self.admin)
        self.client.post(reverse('accounts:booking_status', args=['ticket', tb.pk, 'Confirmed']))
        tb.refresh_from_db()
        self.assertEqual(tb.status, 'Confirmed')
