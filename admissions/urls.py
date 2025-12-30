# urls.py - UPDATED
from django.urls import path
from . import views 

urlpatterns = [
    path('', views.application_form, name='application_form'),
    path('success/<str:application_id>/', views.application_success, name='application_success'),
    path('track/', views.track_application, name='track_application'),
    path('track/<str:application_id>/', views.track_application_direct, name='track_application_direct'),
]