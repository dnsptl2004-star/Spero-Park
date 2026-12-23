from django.contrib.auth import views as auth_views
from django.urls import path, reverse_lazy
from . import views

app_name = 'accounts'

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('profile/', views.profile_view, name='profile'),
    # Built-in forgot password flow
    path(
        'password-reset/',
        auth_views.PasswordResetView.as_view(
            template_name='accounts/password_reset.html',
            success_url=reverse_lazy('accounts:password_reset_done'),
        ),
        name='password_reset',
    ),
    path(
        'password-reset/done/',
        auth_views.PasswordResetDoneView.as_view(template_name='accounts/password_reset_done.html'),
        name='password_reset_done',
    ),
    path(
        'reset/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(
            template_name='accounts/password_reset_confirm.html',
            success_url=reverse_lazy('accounts:password_reset_complete'),
        ),
        name='password_reset_confirm',
    ),
    path(
        'reset/done/',
        auth_views.PasswordResetCompleteView.as_view(template_name='accounts/password_reset_complete.html'),
        name='password_reset_complete',
    ),
    # Admin Dashboard & Management
    path('dashboard/', views.dashboard, name='dashboard'),
    path('bookings/', views.manage_bookings, name='manage_bookings'),
    path('bookings/<str:kind>/<int:pk>/delete/', views.booking_delete, name='booking_delete'),
    path('bookings/<str:kind>/<int:pk>/<str:new_status>/', views.booking_status, name='booking_status'),
    path('users/', views.manage_users, name='manage_users'),
    path('users/<int:pk>/toggle/', views.toggle_user_active, name='toggle_user_active'),
    path('park-info/', views.park_info_edit, name='park_info_edit'),
    path('manage/<str:model_key>/', views.item_list, name='item_list'),
    path('manage/<str:model_key>/add/', views.item_save, name='item_add'),
    path('manage/<str:model_key>/<int:pk>/edit/', views.item_save, name='item_edit'),
    path('manage/<str:model_key>/<int:pk>/delete/', views.item_delete, name='item_delete'),
    path('enquiries/', views.enquiry_list, name='enquiry_list'),
    path('enquiries/<int:pk>/reply/', views.enquiry_reply, name='enquiry_reply'),
    path('enquiries/<int:pk>/mark/<str:status>/', views.enquiry_mark, name='enquiry_mark'),
    path('enquiries/<int:pk>/delete/', views.enquiry_delete, name='enquiry_delete'),
    path('reviews/', views.moderate_reviews, name='moderate_reviews'),
    path('reviews/<int:pk>/toggle/', views.toggle_review, name='toggle_review'),
    path('reports/', views.reports, name='reports'),
]
