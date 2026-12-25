from rest_framework import serializers
from .models import student

class student_serializer(serializers.Serializer):
    Name=serializers.CharField(max_length=20)
    email=serializers.CharField(max_length=20)
    city=serializers.CharField(max_length=20)

    def create(self, validated_data):
        return student.objects.create(**validated_data)

    def update(self,instance,validate_data):
        instance.Name=validate_data.get('Name',instance.Name)
        instance.email=validate_data.get('email',instance.email)
        instance.city=validate_data.get('city',instance.city)
        instance.save()
        return instance
