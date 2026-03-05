from django.db import models

class Student(models.Model):
    student_id=models.IntegerField()
    student_name=models.CharField(max_length=20)
    student_age=models.IntegerField()
    course=models.CharField(max_length=20)
    email=models.EmailField(max_length=30)
    phone=models.CharField(null=True, blank=True)


class Contact(models.Model):

    name=models.CharField(max_length=100)
    mobile_number=models.CharField(max_length=15, unique=True)
