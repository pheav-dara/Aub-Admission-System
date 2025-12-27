from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.application_form, name="application_form"),    
   
]