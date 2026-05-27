from django.db import models

# Create your models here.
class Student(models.Model):
    id=models.IntegerField(primary_key=True)
    name=models.CharField(max_length=55)
    email=models.EmailField()
class Employee(models.Model):
    emp_id=models.IntegerField(primary_key=True)
