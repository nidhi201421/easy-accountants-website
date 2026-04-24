from django.db import models
from django.utils.text import slugify
from django_ckeditor_5.fields import CKEditor5Field

# Create your models here.

class HeroSlide(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=300)
    description = CKEditor5Field(config_name='extends')
    background_image = models.ImageField(upload_to='hero/')
    button_text = models.CharField(max_length=100, default="Book Now")
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title

class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    text = CKEditor5Field(config_name='extends')
    rating = models.PositiveIntegerField(default=5)

    def __str__(self):
        return self.name

class AboutPage(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=300, blank=True)
    description = CKEditor5Field(config_name='extends')
    experience_years = models.IntegerField(default=10)
    image = models.ImageField(upload_to='about/')
    button_text = models.CharField(max_length=100, default="Book Now")

    def __str__(self):
        return self.title
    
class AboutFeature(models.Model): 
    about = models.ForeignKey(AboutPage, on_delete=models.CASCADE, related_name='features')   
    text = models.CharField(max_length=200)
    order = models.PositiveIntegerField(default=0) 

    def __str__(self):
        return self.text


class Vision(models.Model):
    image = models.ImageField(upload_to='vision/', blank=True, null=True)
    title = models.CharField(max_length=200)
    description = CKEditor5Field(config_name='extends')
    button_text = models.CharField(max_length=100, default="Book Now")

    def __str__(self):
        return self.title

# VISION FEATURES (used in about page)
class VisionFeature(models.Model):
    vision = models.ForeignKey(Vision, on_delete=models.CASCADE, related_name='features')    
    text = models.CharField(max_length=200)
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.text   
    
# TEAM MEMBERS (used in multiple pages)
class TeamMember(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    image = models.ImageField(upload_to='team/',blank=True, null=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.name                
    

# SERVICES (used in multiple pages)
class Service(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True,blank=True)
    subtitle = models.CharField(max_length=300, blank=True)
    description = CKEditor5Field(config_name='extends')
    image = models.ImageField(upload_to='services/', blank=True, null=True)

    section1_title = models.CharField(max_length=200, blank=True)
    section1_description = CKEditor5Field(config_name='extends', blank=True)
    section1_points = CKEditor5Field(config_name='extends', blank=True)

    section2_title = models.CharField(max_length=200, blank=True)
    section2_description = CKEditor5Field(config_name='extends', blank=True)
    section2_points = CKEditor5Field(config_name='extends', blank=True)

    button_text = models.CharField(max_length=100, default="Book Now")

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
    
class ServiceFAQ(models.Model):
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='faqs')
    question = models.CharField(max_length=300)
    answer = models.TextField()

    def __str__(self):
        return self.question   


# CLIENTS PAGE
class Industry(models.Model):
    name = models.CharField(max_length=200)
    icon = models.CharField(max_length=50)
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name


# CONTACT FORM
class ContactMessage(models.Model):
    first_name = models.CharField(max_length=200)
    last_name = models.CharField(max_length=200)
    phone = models.CharField(max_length=20)
    email = models.EmailField(blank=True, null=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class TaxForm(models.Model):
    # Personal Info
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    dob = models.DateField()
    tfn = models.CharField(max_length=20, blank=True)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    address = models.TextField(blank=True)
    residency_status = models.CharField(max_length=50, blank=True)
    financial_year = models.CharField(max_length=20)

    # Income
    employer_name = models.CharField(max_length=200, blank=True)
    abn = models.CharField(max_length=50, blank=True)
    gross_income = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    tax_withheld = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    other_income = models.TextField(blank=True)  # store checkbox values as text

    # Deductions
    deductions = models.TextField(blank=True)  # checkbox values
    signature = models.ImageField(upload_to='signatures/', blank=True, null=True)
    notes = models.TextField(blank=True,null=True)

    # Bank
    bank_name = models.CharField(max_length=200, blank=True)
    account_name = models.CharField(max_length=200, blank=True)
    bsb = models.CharField(max_length=20, blank=True)
    account_number = models.CharField(max_length=50, blank=True)
    onedrive_url = models.URLField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"   
    

class Booking(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)

    date = models.DateField()
    time = models.TimeField()

    message = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.date} {self.time}"    