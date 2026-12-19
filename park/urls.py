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
]
