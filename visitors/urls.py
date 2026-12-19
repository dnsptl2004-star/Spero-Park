from django.urls import path
from . import views

app_name = 'visitors'

urlpatterns = [
    path('enquiry/', views.enquiry_create, name='enquiry_create'),
]
