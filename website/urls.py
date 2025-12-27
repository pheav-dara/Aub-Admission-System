from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.aub_website, name="aub_website"),    
    path('programs/', views.programs, name="programs"),    
]
