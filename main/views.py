from django.shortcuts import render, get_object_or_404, redirect
from .models import Booking, HeroSlide, Industry, ServiceFAQ, Testimonial, AboutPage, TeamMember, Service, ContactMessage, TaxForm, Vision, VisionFeature
from django.contrib import messages

# Create your views here.


def home(request):
    slides = HeroSlide.objects.all().order_by('order')
    about = AboutPage.objects.first()
    vision= Vision.objects.first()
    testimonials = Testimonial.objects.all()
    services = Service.objects.all()[:6]
    faqs = ServiceFAQ.objects.select_related('service')
    return render(request, 'frontend/pages/index.html', {'slides': slides, 'about': about,'vision': vision, 'testimonials': testimonials, 'services': services, 'faqs': faqs})


def about(request):
    about = AboutPage.objects.first()
    vision = Vision.objects.first()
    features = VisionFeature.objects.filter(vision=vision)
    team = TeamMember.objects.all()
    faqs = ServiceFAQ.objects.select_related('service')

    return render(request, 'frontend/pages/about.html', {
        'about': about,
        'vision': vision,
        'features': features,
        'team': team,
        'faqs': faqs
    })

def service(request):
    services = Service.objects.all()[:6]
    about = AboutPage.objects.first()
    faqs = ServiceFAQ.objects.select_related('service')
    return render(request, 'frontend/pages/services.html', {'about':about, 'services': services, 'faqs': faqs})

def service_detail(request, slug):
    about = AboutPage.objects.first()
    service = get_object_or_404(Service, slug=slug)
    faqs = ServiceFAQ.objects.all()
    service.section1_points_list = service.section1_points.splitlines() if service.section1_points else []
    service.section2_points_list = service.section2_points.splitlines() if service.section2_points else []

    return render(request, 'frontend/pages/service_detail.html', {
        'about': about,
        'service': service,
        'faqs': faqs
  
    })


def industry(request):
    industries = Industry.objects.all().order_by('order')
    testimonials = Testimonial.objects.all()
    about = AboutPage.objects.first()

    return render(request, 'frontend/pages/clients.html', {
        'industries': industries,
        'testimonials': testimonials,
        'about': about
    })


def contact(request):
    about = AboutPage.objects.first()
    if request.method == "POST":
        ContactMessage.objects.create(
            first_name=request.POST.get('first_name'),
            last_name=request.POST.get('last_name'),
            phone=request.POST.get('phone'),    
            email=request.POST.get('email'),
            message=request.POST.get('message'),
        )
        messages.success(request, "Message sent successfully!")
        return redirect('contact')

    return render(request, 'frontend/pages/contact.html', {'about': about})

def safe_decimal(value):
    try:
        return float(value) if value else None
    except:
        return None
    
from .utils.onedrive import upload_to_onedrive
from .utils.pdf_generator import generate_tax_pdf
import base64
from django.core.files.base import ContentFile

def tax_form(request): 
    about = AboutPage.objects.first()

    if request.method == "POST":

        signature_data = request.POST.get('signature_data')
        signature_file = None

        # Convert base64 → image
        if signature_data:
            format, imgstr = signature_data.split(';base64,')
            ext = format.split('/')[-1]

            signature_file = ContentFile(
                base64.b64decode(imgstr),
                name=f"signature.{ext}"
            )

        # ✅ SAVE OBJECT (IMPORTANT FIX)
        obj = TaxForm.objects.create(
            first_name=request.POST.get('first_name'),
            last_name=request.POST.get('last_name'),
            dob=request.POST.get('dob'),
            tfn=request.POST.get('tfn'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            address=request.POST.get('address'),
            residency_status=request.POST.get('residency_status'),
            financial_year=request.POST.get('financial_year'),

            employer_name=request.POST.get('employer_name'),
            abn=request.POST.get('abn'),
            gross_income=safe_decimal(request.POST.get('gross_income')),
            tax_withheld=safe_decimal(request.POST.get('tax_withheld')),

            notes=request.POST.get('notes'),
            bank_name=request.POST.get('bank_name'),
            account_name=request.POST.get('account_name'),
            bsb=request.POST.get('bsb'),
            account_number=request.POST.get('account_number'),

            signature=signature_file
        )

        # ✅ STEP 1: Generate PDF
        pdf_path = generate_tax_pdf(obj)

        # ✅ STEP 2: Upload to OneDrive
        response = upload_to_onedrive(pdf_path, f"taxform_{obj.id}.pdf")

        # ✅ STEP 3: Save OneDrive URL
        obj.onedrive_url = response.get("webUrl", "")
        obj.save()

        return redirect('tax_form')

    return render(request, 'frontend/pages/tax-form.html', {'about': about})

def booking_page(request):
    about = AboutPage.objects.first()
    if request.method == "POST":
        Booking.objects.create(
            name=request.POST.get("name"),
            email=request.POST.get("email"),
            phone=request.POST.get("phone"),
            date=request.POST.get("date"),
            time=request.POST.get("time"),
            message=request.POST.get("message"),
        )
        messages.success(request, "Booking request sent successfully!")
        return redirect("home")

    return render(request, "frontend/pages/booking.html", {'about': about})