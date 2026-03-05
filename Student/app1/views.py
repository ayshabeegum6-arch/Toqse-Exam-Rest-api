from django.shortcuts import render
from rest_framework.permissions import IsAuthenticated
from app1.models import Student
from app1.serializers import StudentSerializer

from rest_framework import viewsets
class StudentView(viewsets.ModelViewSet):
    permission_classes=[IsAuthenticated]
    queryset=Student.objects.all()
    serializer_class=StudentSerializer
from app1.serializers import UserSerializer
from django.contrib.auth.models import User

class UserView(viewsets.ModelViewSet):
    queryset=User.objects.all()
    serializer_class=UserSerializer

from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def filter_by_course(request, course_name):
    students = Student.objects.filter(course__iexact=course_name)
    serializer = StudentSerializer(students, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def filter_by_age(request, age):
    students = Student.objects.filter(age__gt=age)
    serializer = StudentSerializer(students, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def search_by_name(request, keyword):
    students = Student.objects.filter(name__icontains=keyword)
    serializer = StudentSerializer(students, many=True)
    return Response(serializer.data)
from app1.models import Contact
from app1.serializers import ContactSerializer
class ContactView(viewsets.ModelViewSet):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer

from rest_framework.views import APIView
from rest_framework.response import Response
from app1.models import Contact
from app1.serializers import ContactSerializer
@api_view(['GET'])
def check_mobile_number(request, mobile_number):
    try:
        contact = Contact.objects.get(mobile_number=mobile_number)
        return Response({"message": "Mobile number already registered."})
    except Contact.DoesNotExist:
        return Response({"message": "Mobile number not found."})