from django.contrib import admin
from django.urls import path,include
from . import views


urlpatterns = [
   path("",views.home),
   path("about",views.about),
   path("reg",views.reg),
   path("register",views.register),
   path("viewdata",views.viewdata),
   # path("delete/<int:id>",views.delete),
   path("delete",views.delete),
   path("update",views.update),
   path("update",views.update),
   path("login",views.login), 
   path("logout",views.logout), 
   path("login_save",views.login_save), 
   path("dashboard",views.dashboard), 
   path("add_cookie",views.add_cookie), 
   path("view_cookie",views.view_cookie), 
   path("fileupload",views.fileupload), 
   path("file_save",views.file_save), 
   path("demo",views.demo), 
   path("form",views.form), 
   path("user_form",views.user_reg), 
   path("user_form_save",views.user_form_save),
   path("user_form_view",views.user_form_view , name="user_form_view"),
   path("reset",views.reset),
   path("reset_pass",views.reset_pass),
]