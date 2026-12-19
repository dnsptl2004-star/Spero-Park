from django.urls import path
from . import views

app_name = 'park'

urlpatterns = [
    path('', views.home, name='home'),
    path('facilities/', views.facility_list, name='facility_list'),
    path('facilities/<int:pk>/', views.facility_detail, name='facility_detail'),
    path('attractions/', views.attraction_list, name='attraction_list'),
    path('attractions/<int:pk>/', views.attraction_detail, name='attraction_detail'),
    path('activities/', views.activity_list, name='activity_list'),
    path('activities/<int:pk>/', views.activity_detail, name='activity_detail'),
    path('services/', views.services, name='services'),
    path('about/', views.services, name='about'),
    path('events/', views.event_list, name='event_list'),
    path('gallery/', views.gallery_list, name='gallery_list'),
    path('faq/', views.faq, name='faq'),
]
