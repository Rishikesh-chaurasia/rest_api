from django.db import models
class Student(models.Model):
    name=models.CharField(max_length=100)
    age=models.IntegerField()
    city=models.CharField(max_length=100)
    
    def __str__(Self):
        return Self.name

# Create your models here.
