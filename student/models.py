from django.db import models

# Create your models here.

class Student(models.Model):
    name=models.CharField(max_length=100)
    age=models.IntegerField()
    pic=models.ImageField(upload_to='student_pics/')
    aadhar=models.FileField(upload_to='student_aadhar/')

    def __str__(self) -> str:
        return f'{self.name}'