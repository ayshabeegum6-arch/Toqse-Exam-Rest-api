from app1.models import Student
from rest_framework import serializers

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model=Student
        fields='__all__'

from django.contrib.auth.models import User
#
#
class UserSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username','password','email','first_name','last_name']

    def create(self,validated_data):
        user=User.objects.create_user(**validated_data)
        return user

from app1.models import Contact

class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = '__all__'