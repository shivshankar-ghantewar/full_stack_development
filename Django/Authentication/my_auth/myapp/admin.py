from django.contrib import admin
from .models import Student,address,plant,candidate,skills,author,book,child1,child2,job,proxy_job

# Register your models here.

admin.site.register([Student,address,plant,candidate,skills,author,book,child1,child2,job,proxy_job])