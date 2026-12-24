from django.urls import path
from . import views

urlpatterns = [

    path('login/', views.admin_login, name='admin_login'),

    path(
        '',
        views.dashboard,
        name='dashboard'
    ),

    path(
        'application/<int:application_id>/',
        views.application_detail,
        name='application_detail'
    ),

    path(
        'application/<int:application_id>/confirm/',
        views.confirm_application,
        name='confirm_application'
    ),

    path(
        'application/<int:application_id>/delete/',
        views.delete_application,
        name='delete_application'
    ),

    path('logout/', views.admin_logout, name='admin_logout'),

    path('change-password/', views.change_password, name='change_password'),

    path('account-settings/', views.account_settings, name='account_settings'),

]