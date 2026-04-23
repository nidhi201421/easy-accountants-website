from django.urls import path 
from .views import *
from . import views

app_name = 'customDashboard'

urlpatterns=[
   
   #Intial Dashboard direct 
#    path('createHeroSection', createHeroSection, name="createHeroSection"),



    # User login and logout
    path('', login, name="login"),
    path('logout/', logout, name="logout"), 
    
    # Password Change and Forgot Password
    path("changePassword/", changePassword, name="changePassword"),
    path('forgotPassword/', forgot_password, name="forgotPassword"),
    path('verifyOtp/', verify_otp, name="verifyOtp"),
    path('resetPassword/', reset_password, name="resetPassword"),

    #Profile
    path('viewProfile/',viewProfile, name="viewProfile"),
    path('editProfile/',editProfile, name="editProfile"),

    path('hero/', views.hero_list, name='hero_list'),
    path('hero/delete/<int:id>/', views.hero_delete, name='hero_delete'),

    path('about/', views.about_list, name='about_list'),
    path('about/delete/<int:id>/', views.about_delete, name='about_delete'),
    
    path('about-feature/', views.about_feature_list, name='about_feature_list'),
    path('about-feature/delete/<int:id>/', views.about_feature_delete, name='about_feature_delete'),

    path('testimonial/', views.testimonial_list, name='testimonial_list'),
    path('testimonial/delete/<int:id>/', views.testimonial_delete, name='testimonial_delete'),

    path('vision/', views.vision_list, name='vision_list'),
    path('vision/delete/<int:id>/', views.vision_delete, name='vision_delete'),

    path('vision-features/', views.vision_feature_list, name='vision_feature_list'),
    path('vision-features/delete/<int:id>/', views.vision_feature_delete, name='vision_feature_delete'),

    path('team/', views.team_list, name='team_list'),
    path('team/delete/<int:id>/', views.team_delete, name='team_delete'),

    path('services-admin/', views.service_list, name='service_list'),
    path('services-admin/delete/<int:id>/', views.service_delete, name='service_delete'),

    path('service-faq/', views.faq_list, name='faq_list'),
    path('service-faq/delete/<int:id>/', views.faq_delete, name='faq_delete'),

    path('industry/', views.industry_list, name='industry_list'),
    path('industry/delete/<int:id>/', views.industry_delete, name='industry_delete'),

    path('contact-messages/', views.contact_list, name='contact_list'),
    path('contact-messages/delete/<int:id>/', views.contact_delete, name='contact_delete'),

    path('tax-forms/', views.taxform_list, name='taxform_list'),
    path('tax-forms/delete/<int:id>/', views.taxform_delete, name='taxform_delete'),

    path('booking/', views.booking_list, name='booking_list'),
    path('booking/delete/<int:id>/', views.booking_delete, name='booking_delete'),

]