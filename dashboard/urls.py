from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.portal_home, name='home'),
    path('enquiries/', views.enquiry_inbox, name='enquiry_inbox'),
    path('enquiries/<int:pk>/reply/', views.enquiry_reply, name='enquiry_reply'),
    path('bookings/', views.booking_list, name='booking_list'),
    path('bookings/<int:pk>/checkin/', views.booking_checkin, name='booking_checkin'),
    path('content/<str:model_key>/', views.content_list, name='content_list'),
    path('content/<str:model_key>/add/', views.content_form, name='content_add'),
    path('content/<str:model_key>/<int:pk>/edit/', views.content_form, name='content_edit'),
    path('content/<str:model_key>/<int:pk>/delete/', views.content_delete, name='content_delete'),
    path('reports/', views.reports, name='reports'),
    path('reports/export/', views.reports_export_csv, name='reports_export_csv'),
    path('settings/', views.site_settings_edit, name='site_settings'),
    path('audit/', views.audit_log_list, name='audit_log'),
]
