from django.urls import path
from . import views

urlpatterns = [
    path('', views.aub_website, name='aub_website'),
    path('programs/', views.programs_list, name='programs_list'),
    # path('website/track-application/', views.track_application, name='track_application'),
    
]