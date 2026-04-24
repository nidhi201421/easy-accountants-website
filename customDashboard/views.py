from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login as login_user, logout as logout_user, update_session_auth_hash, get_user_model
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from customDashboard.forms import  UserProfileForm
import random
from datetime import datetime, timedelta
from django.core.mail import send_mail
from django.conf import settings
from django.urls import reverse


# Create your views here.


# Intial Dashboard Views 
# def createHeroSection(request):
#     return render(request, 'dashboard/hero/heroSection.html')


# User login 
def login(request):
    if request.method =="POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login_user(request, user)
            return redirect('customDashboard:hero_list')
        else:
            messages.error(request, "Invalid Username or Password")
            return redirect('customDashboard:login')
    return render(request, 'dashboard/login.html')

    
# User Logout 
def logout(request):
    logout_user(request)
    return redirect('customDashboard:login')

# ChangePassword 
@login_required
def changePassword(request):
    if request.method == "POST":
        form = PasswordChangeForm(request.user, request.POST)

        if form.is_valid():
            user = form.save()

            # IMPORTANT: Keep user logged in after password change
            update_session_auth_hash(request, user)

            messages.success(request, "Your password was updated successfully.")
            return redirect("customDashboard:changePassword")  # or redirect to dashboard

        else:
            messages.error(request, "Please correct the errors below.")

    else:
        form = PasswordChangeForm(request.user)

    return render(request, "dashboard/change_pass.html", {"form": form})


User = get_user_model()

def forgot_password(request):
    if request.method == "POST":
        email = request.POST.get("email")

        try:
            user = User.objects.get(email=email)

            otp = random.randint(100000, 999999)

            request.session['reset_email'] = email
            request.session['reset_otp'] = str(otp)
            request.session['otp_expiry'] = (
                datetime.now() + timedelta(minutes=5)
            ).strftime('%Y-%m-%d %H:%M:%S')

            subject = "Password Reset OTP"
            message = f""" 
                      Hello {user.username},
                      Your OTP is: {otp}
                      Valid for 5 minutes."""

            send_mail(
                subject,
                message,
                settings.EMAIL_HOST_USER,
                [email],
                fail_silently=False,
            )

            messages.success(request, "OTP sent to your email.")
            return redirect('verifyOtp')

        except User.DoesNotExist:
            messages.error(request, "Email not registered.")

    return render(request, "dashboard/forgot_password.html")


def verify_otp(request):
    email = request.session.get('reset_email')
    stored_otp = request.session.get('reset_otp')
    expiry = request.session.get('otp_expiry')

    if not email:
        return redirect('forgotPassword')

    if request.method == "POST":
        entered_otp = request.POST.get("otp")

        if not stored_otp:
            messages.error(request, "Session expired.")
            return redirect('forgotPassword')

        expiry_time = datetime.strptime(expiry, '%Y-%m-%d %H:%M:%S')
        if datetime.now() > expiry_time:
            messages.error(request, "OTP expired.")
            return redirect('forgotPassword')

        if entered_otp == stored_otp:
            return redirect('resetPassword')
        else:
            messages.error(request, "Invalid OTP.")

    return render(request, "dashboard/verify_otp.html", {"email": email})


def reset_password(request):
    email = request.session.get('reset_email')

    if not email:
        return redirect('forgotPassword')

    if request.method == "POST":
        password = request.POST.get("password")
        password2 = request.POST.get("password2")

        if password != password2:
            messages.error(request, "Passwords do not match.")
            return redirect('resetPassword')

        user = User.objects.get(email=email)
        user.set_password(password)
        user.save()

        request.session.flush()

        messages.success(request, "Password reset successful.")
        return redirect('customDashboard:login')

    return render(request, "dashboard/reset_password.html")


# Profile 
@login_required
def viewProfile(request):
    return render(request, 'dashboard/profile/profileView.html', {'user':request.user})


@login_required
def editProfile(request):
    if request.method == "POST":
        form = UserProfileForm(
            request.POST,
            request.FILES,
            instance=request.user
        )

        if form.is_valid():
            form.save()
            return redirect('customDashboard:viewProfile')

    else:
        form = UserProfileForm(instance=request.user)

    return render(request, 'dashboard/profile/editProfile.html', {'form': form})

from main.models import AboutFeature, Booking, ContactMessage, HeroSlide, AboutPage, Industry, Service, ServiceFAQ, TaxForm, TeamMember, Testimonial, Vision, VisionFeature
from .forms import AboutFeatureForm, HeroSlideForm, AboutPageForm, IndustryForm, ServiceFAQForm, ServiceForm, TeamMemberForm, TestimonialForm, VisionFeatureForm, VisionForm

# # ================= SITE SETTING =================

# def site_list(request):
#     site = SiteSetting.objects.first()  
#     if request.method == 'POST':
#      setting_id = request.POST.get('setting_id')
#      if setting_id:
#       site_instance = get_object_or_404(SiteSetting, id=setting_id)
#       form = SiteSettingForm(request.POST, request.FILES, instance=site_instance)
#      else:
#       form = SiteSettingForm(request.POST, request.FILES)
        
#      if form.is_valid():
#             form.save()
#             messages.success(request, "Site settings saved successfully!")
#             return redirect('customDashboard:site_list')
#      else:
#             messages.error(request, "Failed to save site settings. Check the form.")
#     else:
#        form = SiteSettingForm(instance=site)

#     context = {
#         'settings': [site] if site else [],
#         'form': form
#     }
#     return render(request, 'backend/site_settings.html', context)


# def site_delete(request, id):
#     obj = get_object_or_404(SiteSetting, id=id)
#     obj.delete()
#     messages.success(request, "Site setting deleted successfully!")
#     return redirect('customDashboard:site_list')


# ================= HERO =================

def hero_list(request):
    data = HeroSlide.objects.all().order_by('order')

    if request.method == "POST":
        hero_id = request.POST.get("hero_id")

        if hero_id:
            instance = get_object_or_404(HeroSlide, id=hero_id)
            form = HeroSlideForm(request.POST, request.FILES, instance=instance)

            if form.is_valid():
                form.save()
                messages.success(request, "Hero updated successfully!")
                return redirect(reverse('customDashboard:hero_list'))
            else:
                messages.error(request, "Update failed!")

        else:
            form = HeroSlideForm(request.POST, request.FILES)

            if form.is_valid():
                form.save()
                messages.success(request, "Hero created successfully!")
                return redirect(reverse('customDashboard:hero_list'))
            else:
                messages.error(request, "Creation failed!")
    else:
        form = HeroSlideForm()

    return render(request, 'dashboard/hero/heroSection.html', {
        'data': data,
        'form': form
    })


def hero_delete(request, id):
    hero = get_object_or_404(HeroSlide, id=id)
    hero.delete()
    messages.success(request, "Hero deleted successfully!")
    return redirect('customDashboard:hero_list')

# ================= ABOUT =================

def about_list(request):
    data = AboutPage.objects.all().order_by('-id')

    if request.method == 'POST':
        about_id = request.POST.get('about_id')
        if about_id: 
            instance = get_object_or_404(AboutPage, id=about_id)
            form = AboutPageForm(request.POST, request.FILES, instance=instance)
            if form.is_valid():
                form.save()
                messages.success(request, "About Page updated successfully!")
                return redirect(reverse('customDashboard:about_list'))
            else:
                messages.error(request, "Failed to update About Page. Check the form.")
        else:  
            form = AboutPageForm(request.POST, request.FILES)
            if form.is_valid():
                form.save()
                messages.success(request, "About Page created successfully!")
                return redirect(reverse('customDashboard:about_list'))
            else:
                print(form.errors)
                messages.error(request, form.errors)
    else:
        form = AboutPageForm()

    context = {
        'data': data,
        'form': form
    }
    return render(request, 'backend/about.html', context)


def about_delete(request, id):
    instance = get_object_or_404(AboutPage, id=id)
    instance.delete()
    messages.success(request, "About Page deleted successfully!")
    return redirect('customDashboard:about_list')

# ================== ABOUT FEATURE =================

def about_feature_list(request):
    data = AboutFeature.objects.select_related('about').order_by('order')

    about = AboutPage.objects.first()

    # 🔥 IMPORTANT CHECK
    if not about:
        messages.error(request, "Create About Page first!")
        return redirect('customDashboard:about_list')

    if request.method == "POST":
        feature_id = request.POST.get("feature_id")

        if feature_id:
            instance = get_object_or_404(AboutFeature, id=feature_id)
            form = AboutFeatureForm(request.POST, instance=instance)
        else:
            form = AboutFeatureForm(request.POST)

        if form.is_valid():
            obj = form.save(commit=False)
            obj.about = about   # ✅ ALWAYS SET
            obj.save()
            messages.success(request, "Feature saved successfully!")
            return redirect('customDashboard:about_feature_list')
        else:
            messages.error(request, form.errors)

    else:
        form = AboutFeatureForm()

    return render(request, 'backend/about_feature.html', {
        'data': data,
        'form': form
    })


def about_feature_delete(request, id):
    feature = get_object_or_404(AboutFeature, id=id)
    feature.delete()
    messages.success(request, "Feature deleted successfully!")
    return redirect('customDashboard:about_feature_list')

# ================= TESTIMONIAL =================
def testimonial_list(request):
    data = Testimonial.objects.all().order_by('-id')
    
    if request.method == 'POST':
        testimonial_id = request.POST.get('testimonial_id')

        if testimonial_id:  
            instance = get_object_or_404(Testimonial, id=testimonial_id)
            form = TestimonialForm(request.POST, request.FILES, instance=instance)
            if form.is_valid():
                form.save()
                messages.success(request, "Testimonial updated successfully!")
                return redirect(reverse('customDashboard:testimonial_list'))
            else:
                messages.error(request, "Failed to update testimonial. Check the form.")
        else:
            form = TestimonialForm(request.POST, request.FILES)
            if form.is_valid():
                form.save()
                messages.success(request, "Testimonial created successfully!")
                return redirect(reverse('customDashboard:testimonial_list'))
            else:
                messages.error(request, "Failed to create testimonial. Check the form.")

    else:
        form = TestimonialForm()

    return render(request, 'backend/testimonials.html', {'data': data   , 'form': form})



def testimonial_delete(request, id):
    obj = get_object_or_404(Testimonial, id=id)
    obj.delete()
    messages.success(request, "Testimonial deleted successfully!")
    return redirect('customDashboard:testimonial_list')


# # ================= VISION =================
def vision_list(request):
    data = Vision.objects.all().order_by('-id')
    
    if request.method == 'POST':
        vision_id = request.POST.get('vision_id')
        if vision_id:
            instance = get_object_or_404(Vision, id=vision_id)
            form = VisionForm(request.POST, request.FILES, instance=instance)
            if form.is_valid():
                form.save()
                messages.success(request, "Vision updated successfully!")
                return redirect(reverse('customDashboard:vision_list'))
            else:
                messages.error(request, "Failed to update vision. Check the form.")
        else:  
            form = VisionForm(request.POST, request.FILES)
            if form.is_valid():
                form.save()
                messages.success(request, "Vision created successfully!")
                return redirect(reverse('customDashboard:vision_list'))
            else:
                messages.error(request, "Failed to create vision. Check the form.")
    else:
        form = VisionForm()

    context = {
        'data': data,
        'form': form
    }

    return render(request, 'backend/visions.html', context)

def vision_delete(request, id):
    obj = get_object_or_404(Vision, id=id)
    obj.delete()
    return redirect('customDashboard:vision_list')

# ================= VISION FEATURE =================
def vision_feature_list(request):
    vision = Vision.objects.first()
    data = VisionFeature.objects.filter(vision=vision).order_by('order')

    if request.method == "POST":
        feature_id = request.POST.get("feature_id")

        if feature_id:
            instance = get_object_or_404(VisionFeature, id=feature_id)
            form = VisionFeatureForm(request.POST, instance=instance)

            if form.is_valid():
                form.save()
                messages.success(request, "Feature updated successfully!")
                return redirect(reverse('customDashboard:vision_feature_list'))
            else:
                messages.error(request, "Update failed!")

        else:
            form = VisionFeatureForm(request.POST)

            if form.is_valid():
                obj = form.save(commit=False)
                obj.vision = vision
                obj.save()
                messages.success(request, "Feature created successfully!")
                return redirect(reverse('customDashboard:vision_feature_list'))
            else:
                messages.error(request, "Creation failed!")

    else:
        form = VisionFeatureForm()

    return render(request, 'backend/vision_feature.html', {
        'data': data,
        'form': form,
        'vision': vision
    })


def vision_feature_delete(request, id):
    obj = get_object_or_404(VisionFeature, id=id)
    obj.delete()
    messages.success(request, "Feature deleted successfully!")
    return redirect('customDashboard:vision_feature_list')

# ================ TEAM MEMBER ================
def team_list(request):
    data = TeamMember.objects.all().order_by('-id')

    if request.method == "POST":
        team_id = request.POST.get("team_id")

        if team_id:
            instance = get_object_or_404(TeamMember, id=team_id)
            form = TeamMemberForm(request.POST, request.FILES, instance=instance)

            if form.is_valid():
                form.save()
                messages.success(request, "Team member updated successfully!")
                return redirect(reverse('customDashboard:team_list'))
            else:
                messages.error(request, "Update failed!")

        else:
            form = TeamMemberForm(request.POST, request.FILES)

            if form.is_valid():
                form.save()
                messages.success(request, "Team member created successfully!")
                return redirect(reverse('customDashboard:team_list'))
            else:
                messages.error(request, "Creation failed!")

    else:
        form = TeamMemberForm()

    return render(request, 'backend/team.html', {
        'data': data,
        'form': form
    })


def team_delete(request, id):
    obj = get_object_or_404(TeamMember, id=id)
    obj.delete()
    messages.success(request, "Team member deleted successfully!")
    return redirect('customDashboard:team_list')

# ================ SERVICE ================
def service_list(request):
    data = Service.objects.all().order_by('-id')

    if request.method == "POST":
        service_id = request.POST.get("service_id")

        if service_id:
            instance = get_object_or_404(Service, id=service_id)
            form = ServiceForm(request.POST, request.FILES, instance=instance)

            if form.is_valid():
                form.save()
                messages.success(request, "Service updated successfully!")
                return redirect(reverse('customDashboard:service_list'))
            else:
                messages.error(request, "Update failed!")

        else:
            form = ServiceForm(request.POST, request.FILES)

            if form.is_valid():
                form.save()
                messages.success(request, "Service created successfully!")
                return redirect(reverse('customDashboard:service_list'))
            else:
                messages.error(request, "Creation failed!")

    else:
        form = ServiceForm()

    return render(request, 'backend/service.html', {
        'data': data,
        'form': form
    })


def service_delete(request, id):
    obj = get_object_or_404(Service, id=id)
    obj.delete()
    messages.success(request, "Service deleted successfully!")
    return redirect('customDashboard:service_list')

# ============== SERVICE FAQ ==============
def faq_list(request):
    service = Service.objects.first()  # or select specific service later
    data = ServiceFAQ.objects.filter(service=service).order_by('-id')

    if request.method == "POST":
        faq_id = request.POST.get("faq_id")

        if faq_id:
            instance = get_object_or_404(ServiceFAQ, id=faq_id)
            form = ServiceFAQForm(request.POST, instance=instance)

            if form.is_valid():
                form.save()
                messages.success(request, "FAQ updated successfully!")
                return redirect(reverse('customDashboard:faq_list'))
            else:
                messages.error(request, "Update failed!")

        else:
            form = ServiceFAQForm(request.POST)

            if form.is_valid():
                obj = form.save(commit=False)
                obj.service = service
                obj.save()
                messages.success(request, "FAQ created successfully!")
                return redirect(reverse('customDashboard:faq_list'))
            else:
                messages.error(request, "Creation failed!")

    else:
        form = ServiceFAQForm()

    return render(request, 'backend/service_faq.html', {
        'data': data,
        'form': form,
        'service': service
    })


def faq_delete(request, id):
    obj = get_object_or_404(ServiceFAQ, id=id)
    obj.delete()
    messages.success(request, "FAQ deleted successfully!")
    return redirect('customDashboard:faq_list')

# ================= INDUSTRY =================
def industry_list(request):
    data = Industry.objects.all().order_by('order')

    if request.method == "POST":
        industry_id = request.POST.get('industry_id')

        if industry_id:
            instance = get_object_or_404(Industry, id=industry_id)
            form = IndustryForm(request.POST, instance=instance)

            if form.is_valid():
                form.save()
                messages.success(request, "Industry updated successfully!")
                return redirect(reverse('customDashboard:industry_list'))
            else:
                messages.error(request, "Failed to update Industry!")

        else:
            form = IndustryForm(request.POST)

            if form.is_valid():
                form.save()
                messages.success(request, "Industry created successfully!")
                return redirect(reverse('customDashboard:industry_list'))
            else:
                messages.error(request, "Failed to create Industry!")

    else:
        form = IndustryForm()

    return render(request, 'backend/industry.html', {
        'data': data,
        'form': form
    })


def industry_delete(request, id):
    instance = get_object_or_404(Industry, id=id)
    instance.delete()
    messages.success(request, "Industry deleted successfully!")
    return redirect('customDashboard:industry_list')

# ================= CONTACT =================
def contact_list(request):
    data = ContactMessage.objects.all().order_by('-created_at')
    return render(request, 'backend/contacts.html', {'data': data})

def contact_delete(request, id):
    instance = get_object_or_404(ContactMessage, id=id)
    instance.delete()
    messages.success(request, "Contact message deleted successfully!")  
    return redirect('customDashboard:contact_list')

# ================= TAX FORM =================

def taxform_list(request):
    data = TaxForm.objects.all().order_by('-created_at')

    return render(request, 'backend/taxform.html', {
        'data': data
    })


def taxform_delete(request, id):
    obj = get_object_or_404(TaxForm, id=id)
    obj.delete()
    messages.success(request, "Tax form deleted successfully!")
    return redirect('customDashboard:taxform_list')

# ================ BOOKING =================
def booking_list(request):
    data = Booking.objects.all().order_by('-created_at')

    return render(request, 'backend/booking.html', {
        'data': data
    })


def booking_delete(request, id):
    booking = get_object_or_404(Booking, id=id)
    booking.delete()
    messages.success(request, "Booking deleted successfully")
    return redirect('customDashboard:booking_list')

