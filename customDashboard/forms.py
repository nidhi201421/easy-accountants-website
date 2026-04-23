from django import forms
from django.contrib.auth import get_user_model
from django_ckeditor_5.widgets import CKEditor5Widget
# from .models import SiteSetting, HeroSection
from main.models import AboutFeature, AboutPage, HeroSlide, Industry, Service, TeamMember, Testimonial, Vision, VisionFeature, ServiceFAQ, ContactMessage, Booking, TaxForm
User = get_user_model()

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'profile_photo'
        ]

class HeroSlideForm(forms.ModelForm):
    class Meta:
        model = HeroSlide
        fields = [ 'title', 'subtitle', 'description', 'background_image', 'button_text', 'order']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'subtitle': forms.TextInput(attrs={'class': 'form-control'}),
            'description': CKEditor5Widget(config_name="extends"),
            'background_image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'button_text': forms.TextInput(attrs={'class': 'form-control'}),
            'order': forms.NumberInput(attrs={'class': 'form-control'}),
        }


class AboutPageForm(forms.ModelForm):
    class Meta:
        model = AboutPage
        fields = [ 'title', 'subtitle', 'description', 'experience_years', 'image']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'subtitle': forms.TextInput(attrs={'class': 'form-control'}),
            'description': CKEditor5Widget(config_name="extends"),
            'experience_years': forms.NumberInput(attrs={'class': 'form-control'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'button_text': forms.TextInput(attrs={'class': 'form-control'}),
        }

class AboutFeatureForm(forms.ModelForm):
    class Meta:
        model = AboutFeature
        fields = [ 'text', 'order']   
        widgets = {
            'text': forms.TextInput(attrs={'class': 'form-control'}),
            'order': forms.NumberInput(attrs={'class': 'form-control'}),
        }    

class VisionForm(forms.ModelForm):
    class Meta:
        model = Vision
        fields = [ 'image', 'title', 'description', 'button_text']
        widgets = {
            'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': CKEditor5Widget(config_name="extends"),
            'button_text': forms.TextInput(attrs={'class': 'form-control'}),
        }        

class VisionFeatureForm(forms.ModelForm):
    class Meta:
        model = VisionFeature
        fields = [ 'text', 'order']   
        widgets = {
            'text': forms.TextInput(attrs={'class': 'form-control'}),
            'order': forms.NumberInput(attrs={'class': 'form-control'}),
        }

class TeamMemberForm(forms.ModelForm):
    class Meta:
        model = TeamMember
        fields = [ 'name', 'position', 'image', 'bio']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'position': forms.TextInput(attrs={'class': 'form-control'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = [ 'title', 'slug', 'subtitle', 'description', 'image', 'section1_title', 'section1_description', 'section1_points', 'section2_title', 'section2_description', 'section2_points', 'button_text']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'slug': forms.TextInput(attrs={'class': 'form-control'}),
            'subtitle': forms.TextInput(attrs={'class': 'form-control'}),
            'description': CKEditor5Widget(attrs={"class":"django_ckeditor_5"},config_name="extends"),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'section1_title': forms.TextInput(attrs={'class': 'form-control'}),
            'section1_description': CKEditor5Widget(attrs={"class":"django_ckeditor_5"},config_name="extends"),
            'section1_points': CKEditor5Widget(attrs={"class":"django_ckeditor_5"},config_name="extends"),
            'section2_title': forms.TextInput(attrs={'class': 'form-control'}),
            'section2_description': CKEditor5Widget(attrs={"class":"django_ckeditor_5"},config_name="extends"),
            'section2_points': CKEditor5Widget(attrs={"class":"django_ckeditor_5"},config_name="extends"),
            'button_text': forms.TextInput(attrs={'class': 'form-control'}),
        }

class ServiceFAQForm(forms.ModelForm):
    class Meta:
        model = ServiceFAQ
        fields = [ 'service', 'question', 'answer'] 
        exclude = ['service']  
        widgets = {
            'service': forms.Select(attrs={'class': 'form-select'}),
            'question': forms.TextInput(attrs={'class': 'form-control'}),
            'answer': CKEditor5Widget(attrs={"class":"django_ckeditor_5"},config_name="extends"),
        }

class IndustryForm(forms.ModelForm):
    class Meta:
        model = Industry
        fields = [ 'name', 'icon', 'order']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'icon': forms.TextInput(attrs={'class': 'form-control'}),
            'order': forms.NumberInput(attrs={'class': 'form-control'}),
        }             

# class SiteSettingForm(forms.ModelForm):
#     class Meta:
#         model = SiteSetting
#         fields = [ 'site_name', 'logo', 'phone', 'email', 'address', 'facebook', 'instagram', 'tiktok', 'google_map_embed']
#         widgets = {
#             'site_name': forms.TextInput(attrs={'class': 'form-control'}),
#             'logo': forms.ClearableFileInput(attrs={'class': 'form-control'}),
#             'phone': forms.TextInput(attrs={'class': 'form-control'}),
#             'email': forms.EmailInput(attrs={'class': 'form-control'}),
#             'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
#             'facebook': forms.URLInput(attrs={'class': 'form-control'}),
#             'instagram': forms.URLInput(attrs={'class': 'form-control'}),
#             'tiktok': forms.URLInput(attrs={'class': 'form-control'}),
#             'google_map_embed': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
#         }

# class HeroSectionForm(forms.ModelForm):
#     class Meta:
#         model = HeroSection
#         fields = ['page', 'title', 'subtitle', 'background_image', 'is_active']
#         widgets = {
#             'page': forms.Select(attrs={'class': 'form-select'}),
#             'title': forms.TextInput(attrs={'class': 'form-control'}),
#             'subtitle': CKEditor5Widget(config_name="extends"),
#             'background_image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
#             'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
#         }

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['name', 'email', 'phone', 'date', 'time', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            }

class TestimonialForm(forms.ModelForm):
    class Meta:
        model = Testimonial
        fields = ['name', 'image', 'text', 'rating']
        widgets = {
            'name': forms.TextInput(attrs={'id': 'id_name', 'class': 'form-control'}),
            'image': forms.ClearableFileInput(attrs={'id': 'id_image', 'class': 'form-control'}),
            'text': CKEditor5Widget(config_name="extends"),
            'rating': forms.NumberInput(attrs={'id': 'id_rating', 'class': 'form-control'}),
        }

class ContactMessageForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['first_name', 'last_name', 'phone', 'email', 'message']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

class TaxFormForm(forms.ModelForm):
    class Meta:
        model = TaxForm
        fields = ['first_name', 'last_name', 'dob', 'tfn', 'phone', 'email', 'address', 'residency_status', 'financial_year', 'employer_name', 'abn', 'gross_income', 'tax_withheld', 'other_income', 'deductions', 'notes', 'bank_name', 'account_name', 'bsb', 'account_number'] 
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'dob': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'tfn': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'residency_status': forms.TextInput(attrs={'class': 'form-control'}),
            'financial_year': forms.TextInput(attrs={'class': 'form-control'}),
            'employer_name': forms.TextInput(attrs={'class': 'form-control'}),
            'abn': forms.TextInput(attrs={'class': 'form-control'}),
            'gross_income': forms.NumberInput(attrs={'class': 'form-control'}),
            'tax_withheld': forms.NumberInput(attrs={'class': 'form-control'}),
            'other_income': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'deductions': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'bank_name': forms.TextInput(attrs={'class': 'form-control'}),
            'account_name': forms.TextInput(attrs={'class': 'form-control'}),
            'bsb': forms.TextInput(attrs={'class': 'form-control'}),
            'account_number': forms.TextInput(attrs={'class': 'form-control'}),
        }   


