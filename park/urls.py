from django.urls import path
from . import views

app_name = 'park'

urlpatterns = [
    path('facilities/', views.facility_list, name='facility_list'),
    path('attractions/', views.attraction_list, name='attraction_list'),
    path('attractions/<slug:slug>/', views.attraction_detail, name='attraction_detail'),
    path('activities/', views.activity_list, name='activity_list'),
    path('activities/<slug:slug>/', views.activity_detail, name='activity_detail'),
    path('services/', views.service_list, name='service_list'),
    path('events/', views.event_list, name='event_list'),
    path('events/<slug:slug>/', views.event_detail, name='event_detail'),
    path('gallery/', views.gallery_list, name='gallery_list'),
    path('notices/', views.notice_list, name='notice_list'),
    path('trails/', views.trail_list, name='trail_list'),
    path('faq/', views.faq_list, name='faq_list'),
]
