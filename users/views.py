from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate,logout
from django.contrib import messages

# Create your views here.


def signup_view(request):
    if request.method == 'POST':
        email=request.POST.get('email')
        password=request.POST.get('password')       
        if User.objects.filter(email=email).exists():
            messages.error(request,'Email already exists')
            return redirect('signup.html')
        user=User.objects.create_user(username=email,email=email,password=password)
        login(request,user)
        return redirect('/dashboard')
    return render(request,'signup.html')



def login_view(request):
    if request.method == 'POST':
        email=request.POST.get('email')
        password=request.POST.get('password')
        user=authenticate(request,username=email,password=password)
        if user:
            login(request,user)
            return redirect('/dashboard')
        else:
            messages.error(request,'Invalid credentials')
    return render(request,'login.html')




def logout_view(request):
    logout(request)
    return redirect('/login/')
        
        

