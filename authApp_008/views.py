from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User,auth
from django.contrib.auth.decorators import login_required

# Create your views here.
def login(request):
    if request.method =='POST':
        username = request.POST['username']
        password = request.POST['password']
        user= auth.authenticate(username=username, password=password)
        if user is not None:
            auth.login(request,user)
            return redirect('home')
        else:
            messages.info(request,'user and password is not currect')
            return redirect('login')
    return render(request, 'authApp\login.html')

def register(request):
    if request.method=='POST':
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        password1 = request.POST['password1']
        if password == password1:
            if User.objects.filter(username=username).exists():
                messages.info(request,'username is already taken')
                return redirect('register')
            elif User.objects.filter(email=email).exists():
                messages.info(request,'email is already taken')
                return redirect('register')
            else:
                user = User.objects.create_user(first_name=first_name, last_name=last_name, username=username, email=email, password=password1)
                user.save()
                return redirect('login')
        else:
            messages.info(request,'password is not matched')
            return redirect('register')
        return redirect('/')
    return render(request,'authApp/register.html')

def logout(request):
    auth.logout(request)
    return redirect('home')

@login_required
def login_required(request):
    return render(request,'authApp/login_required.html')
