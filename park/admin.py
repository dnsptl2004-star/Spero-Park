"""Admin configuration for park content models."""
from django.contrib import admin
from .models import (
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


@admin.register(Facility)
class FacilityAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'location_note', 'is_active', 'updated_at')
    list_filter = ('category', 'is_active')
    search_fields = ('name', 'description', 'location_note')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Attraction)
class AttractionAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'is_published', 'updated_at')
    list_filter = ('category', 'is_published')
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ('name', 'timing', 'age_limit', 'fee_info', 'is_published')
    list_filter = ('is_published',)
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(VisitorService)
class VisitorServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'service_type', 'contact_info', 'is_active')
    list_filter = ('service_type', 'is_active')
    search_fields = ('title', 'description')


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'event_date', 'venue', 'is_published')
    list_filter = ('is_published', 'event_date')
    search_fields = ('title', 'venue', 'description')
    prepopulated_fields = {'slug': ('title',)}


class GalleryImageInline(admin.TabularInline):
    model = GalleryImage
    extra = 1


@admin.register(GalleryAlbum)
class GalleryAlbumAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_published', 'created_at')
    list_filter = ('is_published',)
    search_fields = ('title', 'description')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [GalleryImageInline]


@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display = ('title', 'notice_type', 'expiry_date', 'is_active', 'created_at')
    list_filter = ('notice_type', 'is_active')
    search_fields = ('title', 'message')


@admin.register(Trail)
class TrailAdmin(admin.ModelAdmin):
    list_display = ('name', 'length_km', 'difficulty', 'is_published')
    list_filter = ('difficulty', 'is_published')
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('question', 'order', 'is_published')
    list_filter = ('is_published',)
    search_fields = ('question', 'answer')
