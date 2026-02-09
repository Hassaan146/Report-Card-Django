from django.shortcuts import render,redirect
from .models import *
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from faker import Faker
import random
fake = Faker()
# Create your views here.
def get_students(request):
    queryset = Student.objects.all()
    return render(request, 'Report_Card/students.html', {'queryset': queryset})

def subject_marks(n):
    try:
        student_obj = Student.objects.all()
        for student in student_obj:
            subjects =  Subject.objects.all()
            for subject in subjects:
                SubjectMarks.objects.create(student = student ,subject = subject, marks = random.randint(0,100))
        
    except Exception as e:
        print(e)

def seed_db(n = 10)-> None:
    try:
        for _ in range(n):
            department_obj = Department.objects.all()
            random_index = random.randint(0,len(department_obj)-1)
            student_id  = f"STU-0{random.randint(100,999)}"
            department  = department_obj[random_index]
            student_name  = fake.name()
            student_email = fake.email()
            student_age = random.randint(18,30)
            student_address = fake.address()
            student_id_obj = StudentID.objects.create(student_id = student_id)
            student_obj = Student.objects.create(department=department,student_id = student_id_obj,student_name=student_name,student_email=student_email,student_age=student_age,student_address=student_address)

 
    except Exception as e:
        print(e)

def register(request):
    if request.method == "POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = User.objects.filter(username=username)
        if user.exists():
            messages.info(request,'Username already exists')
            return redirect('/register/')
        user = User.objects.create(first_name=first_name,last_name=last_name,username=username)
        user_pass = User.set_password(password = password)
        user.save()
        messages.info(request,'Account created Successfuly')
        return redirect('login/')
    return render(request,'Report_Card/register.html')

def login_page(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        if not User.objects.filter(username=username).exists():
            messages.info(request,'Invalid Username')
            return redirect('/login/')
        user = authenticate(username=username,password=password)
        if user is None:
            messages.info(request,'Invalid Password')
            return redirect('/login/')
        else:
            login(request,user)
            return redirect('/students')
    
    return render(request,'Report_Card/login.html')

def logout_page(request):
   logout(request)
   return redirect('/login/')
