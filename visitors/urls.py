from django.urls import path
from . import views

app_name = 'visitors'

urlpatterns = [
    path('enquiry/', views.enquiry_create, name='enquiry_create'),
    path('feedback/', views.feedback_list, name='feedback_list'),
    path('book/', views.booking_create, name='booking_create'),
    path('book/success/<str:booking_code>/', views.booking_success, name='booking_success'),
]
