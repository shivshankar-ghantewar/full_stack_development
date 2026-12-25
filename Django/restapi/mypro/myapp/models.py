from django.db import models

# Create your models here.
class student(models.Model):
    Name=models.CharField(max_length=20)
    email=models.CharField(max_length=20)
    city=models.CharField(max_length=20)

    def __str__(self):
        return self.Name