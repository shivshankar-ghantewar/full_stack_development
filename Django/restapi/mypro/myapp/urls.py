from django.contrib import admin
from django.urls import path
from . import views
urlpatterns = [
    path("",views.home),
    path("stud_info/<int:id>",views.stud_info),
    path("reg",views.reg),
    path("update_stud/<int:id>",views.update_stud),
    path("delete_stud/<int:id>",views.delete_stud),
]