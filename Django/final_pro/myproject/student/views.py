from django.shortcuts import render,HttpResponse,redirect
from .models import Reg,emp,users
from .forms import reg_form, user_form
from django.db.models import Count
from django.contrib import messages
from django.contrib.auth import authenticate, login


# Create your views here.
def home(request):
    return render(request,"home.html")

def about(request):
    return render(request,"about.html")

def reg(request):
    return render(request,"reg.html")

def register(request):
    if request.method=="POST":
        fn=request.POST["fullname"]
        em=request.POST["email"]
        con=request.POST["contact"]
        ps=request.POST["password"]
        ct=request.POST["city"]

        r=Reg(fullname=fn,email=em,contact=con,password=ps,city=ct)
        r.save()
        return HttpResponse("form saved successfully")
    else:
        return HttpResponse("failed to insert")

def viewdata(request):
    data=Reg.objects.all().order_by('-id')
    return render(request,"viewdata.html",{'data':data})

# def delete(request,id):
#     Reg.objects.filter(id=id).delete()
#     return redirect("/viewdata")    

def delete(request):
    id=request.GET["id"]
    Reg.objects.filter(id=id).delete()
    return redirect("/viewdata")   

def update(request):
    id=request.GET["id"]
    data=Reg.objects.filter(id=id)
    return render(request,"update.html", {"data":data}) 

def update_data(request):
    if request.method=="POST":
        id=request.POST["id"]
        fn=request.POST["fullname"]
        em=request.POST["email"]
        cn=request.POST["contact"]
        ct=request.POST["city"]
        ps=request.POST["password"]

        Reg.objects.filter(id=id).update(fullname=fn,email=em,contact=cn,city=ct,password=ps)
        return redirect("/viewdata")

def login(request):
    return render(request,"login.html")


def login_save(request):
    if request.method=="POST": 
        em=request.POST["email"]   
        ps=request.POST["password"] 
        data=Reg.objects.filter(email=em,password=ps)  
        if data:
            request.session['username']=em  #session start
            messages.success(request,"registration completed successfully")
            return redirect("/dashboard")
        else:
            messages.warning(request,"registration failed")
            return redirect("/login")

    else:
        return HttpResponse("Error")    

def logout(request):
  return render(request,"login.html")

def dashboard(request):
 if request.session.get("username") is not None:
    email=request.session.get("username")
    data=Reg.objects.filter(email=email)
    return render(request,"dashboard.html",{'data':data})
 else:
     
     return redirect("/login")



def add_cookie(request):
    msg=HttpResponse("cookies set")
    msg.set_cookie("shirt","red")   
    return msg

def view_cookie(request):
    s=request.COOKIES["shirt"]
    return HttpResponse("the color of shirt is " +s)


def fileupload(request):
    return render(request, "file_upload.html")

def file_save(request):
    if request.method=="POST":
        em=request.POST["email"]
        ph=request.FILES["photo"]

        e=emp(em=em,ph=ph)
        e.save()
        return HttpResponse("uploaded successfully")
    else:
        return HttpResponse("Error")


def demo(request):
    return render(request,"demo.html")   


def form(request):
    s=reg_form()
    return render(request, "form.html" ,{'s':s})


def user_reg(request):
    user_form_data=user_form()
    return render(request, "user_form.html",{'u_data':user_form_data})



def user_form_save(request):
    if request.method == "POST":
        form = user_form(request.POST)

        if form.is_valid():
            form.save()
            return redirect("user_form_view")

        else:
            return render(request, "user_form.html", {"form": form})

    else:
        form = user_form()
        return render(request, "user_form.html", {"form": form})





def user_form_view(request):
    all_users = users.objects.all()
    # Count employees according to their role
    role_data = list(
        users.objects.values('role')
        .annotate(total=Count('id'))
    )

    # Prepare salary chart data
    salary_names = []
    salary_values = []

    for user in all_users:
        try:
            salary = float(user.salary)
            salary_names.append(user.fullname)
            salary_values.append(salary)

        except (ValueError, TypeError):
            continue

    context = {
        'all_users': all_users,
        'total_users': all_users.count(),
        'role_data': role_data,
        'salary_names': salary_names,
        'salary_values': salary_values,
    }

    return render(request, 'user_form_view.html', context)


def reset(request):
    return render(request,"reset.html")

def reset_pass(request):
    if request.method=="POST":
        us=request.POST["username"]
        op=request.POST["username"]
        np=request.POST["username"]

        data=authenticate(username=us,password=op)
        if data:
            data.set_password(np)
            data.save()
            return HttpResponse("password reset successfully")
        else:
            return HttpResponse("login failed")
    else:
        return HttpResponse("Error")




