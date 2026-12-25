from django.shortcuts import render,HttpResponse

def home(request):
    return render(request,"home.html")

def addition(request):
     if request.method=="POST":
          n1=request.POST["num1"]
          n2=request.POST["num2"]

          result=int(n1)+int(n2)
          return HttpResponse("addition=%d"%result)
     else:
           return HttpResponse("failed")

def about(request):
    return render(request,"about.html")

def contact(request):
     return render(request,"contact.html")

def gallery(request):
     return render(request,"home.html")
