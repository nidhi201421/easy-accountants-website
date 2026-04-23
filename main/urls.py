from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),

    path('services/', views.service, name='services'),
    path('services/<slug:slug>/', views.service_detail, name='service_detail'),

    path('industry/', views.industry, name='industry'),
    path('contact/', views.contact, name='contact'),
    path('tax-form/', views.tax_form, name='tax_form'),

    path('booking/', views.booking_page, name='booking'),
]