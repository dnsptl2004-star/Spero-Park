from django.urls import path
from . import views

app_name = 'bookings'

urlpatterns = [
    path('', views.book_now, name='book_now'),
    path('ticket/', views.book_ticket, name='book_ticket'),
    path('activity/', views.book_activity, name='book_activity'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('ticket/<int:pk>/cancel/', views.cancel_ticket, name='cancel_ticket'),
    path('activity/<int:pk>/cancel/', views.cancel_activity, name='cancel_activity'),
    path('payment/<str:kind>/<str:booking_code>/', views.test_payment, name='test_payment'),
    path('confirm/<str:kind>/<str:booking_code>/', views.booking_confirmation, name='confirmation'),
]
