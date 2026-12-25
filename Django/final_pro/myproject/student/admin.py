from django.contrib import admin
from .models import Reg,emp,student,users


# Register your models here.
admin.site.register([Reg,emp,student,users])
