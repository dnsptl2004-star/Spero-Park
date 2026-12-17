"""Admin configuration for visitor models."""
from django.contrib import admin
from .models import Enquiry, Feedback, VisitBooking


@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ('subject', 'name', 'email', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('visitor_name', 'rating', 'is_published', 'created_at')
    list_filter = ('rating', 'is_published')
    search_fields = ('visitor_name', 'comment')


@admin.register(VisitBooking)
class VisitBookingAdmin(admin.ModelAdmin):
    list_display = ('booking_code', 'visitor_name', 'visit_date', 'group_size', 'checked_in')
    list_filter = ('checked_in', 'visit_date')
    search_fields = ('booking_code', 'visitor_name', 'visitor_email')
    readonly_fields = ('booking_code', 'checked_in_at')
