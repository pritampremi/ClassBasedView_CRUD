from django.db import models
from django.urls import reverse
# Create your models here.

class School(models.Model):
    name=models.CharField(max_length=100)
    principal=models.CharField(max_length=100)
    location=models.CharField(max_length=150)

    def get_absolute_url(self):
        return reverse('SchoolDetail',kwargs={'pk':self.pk})

class Student(models.Model):
    school=models.ForeignKey(School,on_delete=models.CASCADE,related_name='students')
    name=models.CharField(max_length=100)
    age=models.IntegerField()