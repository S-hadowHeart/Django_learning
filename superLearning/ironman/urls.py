from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    # Hero list and detail
    path('', views.home, name='home'),
    path('<int:hero_id>/', views.contact_hero, name='contact_hero'),
    
    # Review URLs
    path('hero/<int:hero_id>/review/', views.add_review, name='add_review'),
    path('reviews/', views.view_reviews, name='view_reviews'),
    
    # Certificate URLs
    path('hero/<int:hero_id>/certificate/', views.add_certificate, name='add_certificate'),
    path('certificates/', views.view_certificates, name='view_certificates'),
]