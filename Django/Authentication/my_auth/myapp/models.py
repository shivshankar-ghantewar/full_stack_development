from django.db import models

# Create your models here.
class plant(models.Model):
    name=models.CharField(max_length=20)
    photo=models.FileField(upload_to='images')

# onetoone relationship
class Student(models.Model):
    name=models.CharField(max_length=20)
    def __str__(self):
        return self.name

class address(models.Model):
    s=models.OneToOneField(Student,on_delete=models.CASCADE)
    city=models.CharField(max_length=20)
    state=models.CharField(max_length=20)

# manytomany relationship
class skills(models.Model):
    course=models.CharField(max_length=20)

    def __str__(self):
        return self.course

class candidate(models.Model):
    s=models.ManyToManyField(skills)
    name=models.CharField(max_length=20)
    skill=models.CharField(max_length=40)

class author(models.Model):
    name=models.CharField(max_length=20)

    def __str__(self):
        return self.name

class book(models.Model):
    title=models.CharField(max_length=20)
    author=models.ForeignKey(author,on_delete=models.CASCADE)

    def __str__(self):
        return self.title    

class parent(models.Model):
    P_name=models.CharField(max_length=10)
    P_prop=models.CharField(max_length=20)

    class Meta:
        abstract=True

class child1(parent):
    c1_name=models.CharField(max_length=20)   

class child2(parent):
    c1_name=models.CharField(max_length=20)            

class person(models.Model):
    first_name=models.CharField(max_length=20)
    last_name=models.CharField(max_length=20)

    class Meta:
        abstract=True

class employee(person):
    employee_id=models.CharField(max_length=20) 

class manager(employee):
    title=models.CharField(max_length=20)        


class job(models.Model):
    title=models.CharField(max_length=20)
    designation=models.CharField(max_length=20)

    def __str__(self):
        return self.title 

class proxy_job(job):
    class Meta:
        proxy=True
