from django.urls import path
from . import views

urlpatterns = [
    path('', views.transport_application, name='transport_application'),
    path('application/success/', views.application_success, name='application_success'),
]