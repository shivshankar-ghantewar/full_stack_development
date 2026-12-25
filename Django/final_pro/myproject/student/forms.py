
from django.forms import ModelForm

from .models import student,users

class reg_form(ModelForm):
    class Meta:
        model=student
        fields=['fullname','email']

class user_form(ModelForm):
    class Meta:
        model= users
        fields='__all__'       

