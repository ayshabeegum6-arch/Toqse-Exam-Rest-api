from django.db import models

class Student(models.Model):
    id = models.AutoField(primary_key=True)
    name=models.CharField(max_length=20)
    age=models.IntegerField()
    course=models.CharField(max_length=20)
    email=models.EmailField(max_length=30)
    phone=models.CharField(null=True, blank=True)


class Contact(models.Model):

    name=models.CharField(max_length=100)
    mobile_number=models.CharField(max_length=15, unique=True)
