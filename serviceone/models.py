from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=25)
    age = models.IntegerField()
    subject = models.CharField(max_length=30)
    date_of_birth = models.DateField(auto_now=True)

    def __str__(self):
        return self.name

class Task(models.Model):
    task_name = models.CharField(max_length=200)
    description =models.TextField()
    def __str__(self):
        return self.task_name


    

