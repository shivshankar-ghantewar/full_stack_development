from django.shortcuts import render,HttpResponse,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from .models import plant


# Create your views here.

def home(request):
    return render(request,'home.html')

def reg(request):
    return render(request,"reg.html")

def profilesave(request):
    if request.method=="POST":
        fn=request.POST["first_name"]
        ln=request.POST["last_name"]
        em=request.POST["username"]
        ps=request.POST["password"]

        u1=User.objects.create_user(first_name=fn,last_name=ln,username=em,password=ps)
        u1.save()
        return HttpResponse("registration successful")
    else:
        return HttpResponse("something went wrong")

def signin(request):
    return render(request,"signin.html")

def signout(request):
    logout(request)    #session end
    return redirect("signin")

def signcheck(request):
    if request.method=="POST":
        em=request.POST["username"]
        ps=request.POST["password"]

        data=authenticate(username=em,password=ps)

        if data:
            login(request,data)    # session start
            return HttpResponse("Login successful")
        else:
            return HttpResponse("Login failed")

    else:
        return HttpResponse("error")
        
def file(request):
    return render(request, "file.html")

def file_upload(request): 
        if request.method=="POST":   
            name = request.POST['name'] 
            photo = request.FILES['photo']    
            e = plant(name=name, photo=photo)    
            e.save()       
            return HttpResponse("file uploaded successfully") 
        else:      
            return HttpResponse("Fail") 

def reset(request):
    return render(request,"reset.html")       


def reset_pass(request):
    if request.method=="POST":
        em=request.POST["username"]
        op=request.POST["old_password"]
        np=request.POST["new_password"]

        data=authenticate(username=em,password=op)
        if data:
            data.set_password(np)
            data.save()
            return HttpResponse("password reset successfully")
        else:
            return HttpResponse("failed to reset")
    else:
        return HttpResponse("Error")
        
        

