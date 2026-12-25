from django.db import models

# Create your models here.

class Reg(models.Model):
    fullname=models.CharField(max_length=30)
    email=models.CharField(max_length=30)
    contact=models.CharField(max_length=30)
    password=models.CharField(max_length=30)
    city=models.CharField(max_length=30,default="pune")

class emp(models.Model):
    em=models.CharField(max_length=20)
    ph=models.FileField(upload_to='images')

class student(models.Model):
    fullname=models.CharField(max_length=30)
    email=models.CharField(max_length=30)
    contact=models.CharField(max_length=30)
    password=models.CharField(max_length=30)

class users(models.Model):
     fullname=models.CharField(max_length=30)
     email=models.CharField(max_length=30)
     contact=models.CharField(max_length=30)
     role=models.CharField(max_length=40)
     salary=models.CharField(max_length=20)


    