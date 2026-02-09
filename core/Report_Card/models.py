from django.db import models
from faker import Faker
import random
# Create your models here.
fake = Faker()


class Department(models.Model):
    department = models.CharField(max_length=100)
    def __str__(self)-> str:
            return self.department
    class Meta:
        ordering = ['department']
        verbose_name = "Department"
       
        
class StudentID(models.Model):
    student_id = models.CharField(max_length=100)
    def __str__(self)-> str:
        return self.student_id
    class Meta:
        ordering = ['student_id']
        verbose_name = "id"

    


class Student(models.Model):
    department = models.ForeignKey(Department,related_name='depart',on_delete=models.CASCADE)
    student_id = models.OneToOneField(StudentID,related_name='studentid',on_delete=models.CASCADE)
    student_name = models.CharField(max_length=100)
    student_email = models.EmailField(unique=True)
    student_age = models.IntegerField(default=18)
    student_address = models.TextField()
    def __str__(self)-> str:
        return self.student_name
    class Meta:
        ordering = ['student_name']
        verbose_name = "student"
    

class Subject(models.Model):
    subject_name = models.CharField(max_length=100)
    def __str__(self)-> str:
        return self.subject_name
    class Meta:
        ordering = ['subject_name']
        verbose_name = "subject"

class SubjectMarks(models.Model):
    student = models.ForeignKey(Student,on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject,on_delete=models.CASCADE)
    marks = models.IntegerField(default = 0)
    def __str__(self)-> str:
        return f"{self.student.student_name} {self.subject.subject_name} : {self.marks}"
    class Meta:
        unique_together = ['student','subject']
    

