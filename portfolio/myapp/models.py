from django.db import models
from ckeditor.fields import RichTextField
from django.conf import settings

# Create your models here.

class BannerModel(models.Model):
    name = RichTextField()
    title = models.CharField(max_length=255)
    image = models.ImageField(upload_to='banners',null=True,blank=True)
    video = models.FileField(upload_to='banners',null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class SocialModel(models.Model):
        facebook = models.URLField()
        youtube = models.URLField()
        telegram = models.URLField()
        tiktok = models.URLField()
        viber = models.CharField(max_length=255)

class AboutNoteModel(models.Model):
      note = RichTextField()
      created_at = models.DateTimeField(auto_now_add=True)
      updated_at = models.DateTimeField(auto_now=True)
      
class AboutMe(models.Model):
      title = RichTextField()
      descriptions = RichTextField()
      yearof  = models.PositiveIntegerField()
      created_at = models.DateTimeField(auto_now_add=True)
      updated_at = models.DateTimeField(auto_now=True)

class AboutData(models.Model):
   image = models.FileField()
   title =RichTextField()
   description =RichTextField()
   created_at = models.DateTimeField(auto_now_add=True)
   updated_at = models.DateTimeField(auto_now=True)

class uiux(models.Model):
     title =RichTextField()
     description =RichTextField()
     created_at = models.DateTimeField(auto_now_add=True)
     updated_at = models.DateTimeField(auto_now=True)

class CategoryModel(models.Model):
     name = RichTextField()
     created_at = models.DateTimeField(auto_now_add=True)
     updated_at = models.DateTimeField(auto_now=True)

class SvgModel (models.Model):
    svg = models.FileField(upload_to='svg/')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class LastserviceModel(models.Model):
     image = models.FileField()
     title = RichTextField()
     subtitle = RichTextField()
     discription = RichTextField()
     created_at = models.DateTimeField(auto_now_add=True)
     updated_at = models.DateTimeField(auto_now=True)

class ProjectModel(models.Model):
     name = RichTextField
     image = models.ImageField(upload_to='project/')
     desciption = RichTextField()
     Category = models.ForeignKey(
          CategoryModel,
          on_delete=models.CASCADE,
          related_name="category"
     )
     created_at = models.DateField(auto_now_add=True)
     update_at = models.DateField(auto_now=True)
     created_by = models.ForeignKey(
          settings.AUTH_USER_MODEL,
          on_delete=models.SET_NULL,
          null=True,
          blank=True,
          related_name="created_sources"
     )

     

