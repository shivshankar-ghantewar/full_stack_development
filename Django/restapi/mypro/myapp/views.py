from django.shortcuts import render,HttpResponse
from .models import student
from .serializers import student_serializer
from rest_framework.renderers import JSONRenderer
from rest_framework.parsers import JSONParser
from django.views.decorators.csrf import csrf_exempt
import io
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.http import JsonResponse

# Create your views here.

def home(request):
    return HttpResponse("this is home page")

def stud_info(request,id):
    obj_stu=student.objects.get(id=id)
    native_stu=student_serializer(obj_stu)
    json_data=JSONRenderer().render(native_stu.data)

    return HttpResponse(json_data,content_type='application/json')

@csrf_exempt
def reg(request):
    if request.method=="POST":
        json_data=request.body
        stream=io.BytesIO(json_data)
        p_data=JSONParser().parse(stream)
        serializer=student_serializer(data=p_data)
        if serializer.is_valid():
            serializer.save()
            res={"msg":"data stored successfully"}
            json_data=JSONRenderer().render(res)
            return HttpResponse(json_data,content_type='application/json')
        json_data=JSONRenderer().render(serializer.errors)
        return HttpResponse(json_data,content_type='application/json')




@csrf_exempt
def update_stud(request, id):
    if request.method == "PUT":
        if not request.body:
            return HttpResponse(
                "Request body is empty",
                status=400
            )

        try:
            stream = io.BytesIO(request.body)
            p_data = JSONParser().parse(stream)

        except Exception:
            return HttpResponse(
                "Invalid JSON data",
                status=400
            )

        try:
            stud = student.objects.get(id=id)
        except student.DoesNotExist:
            return HttpResponse("Student not found", status=404)

        serializer = student_serializer(stud, data=p_data)

        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data, safe=False)

        return JsonResponse(serializer.errors, status=400)

    return HttpResponse("Invalid Request", status=405)



@csrf_exempt
def delete_stud(request,id):
    data=student.objects.get(id=id)
    data.delete()

    res={"msg":"record deleted"}
    json_data=JSONRenderer().render(res)
    return HttpResponse(json_data,content_type='application/json')