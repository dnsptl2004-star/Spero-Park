from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('park-info/', views.park_info_edit, name='park_info_edit'),
    path('manage/<str:model_key>/', views.item_list, name='item_list'),
    path('manage/<str:model_key>/add/', views.item_save, name='item_add'),
    path('manage/<str:model_key>/<int:pk>/edit/', views.item_save, name='item_edit'),
    path('manage/<str:model_key>/<int:pk>/delete/', views.item_delete, name='item_delete'),
    path('enquiries/', views.enquiry_list, name='enquiry_list'),
    path('enquiries/<int:pk>/mark/<str:status>/', views.enquiry_mark, name='enquiry_mark'),
    path('enquiries/<int:pk>/delete/', views.enquiry_delete, name='enquiry_delete'),
]
