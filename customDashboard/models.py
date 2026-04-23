from django.utils import timezone

from django.db import models
from django.contrib.auth.models import AbstractUser
from django_ckeditor_5.fields import CKEditor5Field
# Create your models here.

class CustomUser(AbstractUser):
    profile_photo=models.ImageField(upload_to='profile_photos/', null=True, blank=True)
    def __str__(self):
        return self.username


# class SiteSetting(models.Model):
#     site_name = models.CharField(max_length=150)
#     logo = models.ImageField(upload_to='logo/', null=True, blank=True)

#     phone = models.CharField(max_length=20)
#     email = models.EmailField()
#     address = models.TextField()

#     facebook = models.URLField(blank=True)
#     instagram = models.URLField(blank=True)
#     tiktok = models.URLField(blank=True)
#     google_map_embed = models.TextField(blank=True)

#     def __str__(self):
#         return self.site_name
    


# class HeroSection(models.Model):
#     pages =[
#         ('about','About'),
#         ('services','Services'),
#         ('clients','Clients'),
#         ('contact','Contact'),
#         ('tax','Tax'),
#     ]

#     page=models.CharField(max_length=100,choices=pages,default='home')
#     title = models.CharField(max_length=200)
#     subtitle = CKEditor5Field(config_name='extends') 
#     background_image = models.ImageField(upload_to='hero/')
#     is_active = models.BooleanField(default=True)

#     def __str__(self):
#         return self.title
    


  





    
       

              