from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login, logout
from django.contrib import messages
from django.utils import timezone

def userlogin(request):
    if request.method == 'POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('user_dashboard')
       
        else:
            messages.error(request,"Please check your username or password!")
            # messages.error(request," Or you can try again later...")
            return redirect('login')
        
    return render(request, 'userlogin.html')

def agentlogin(request):
    if request.method == 'POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('agent_dashboard')
       
        else:
            messages.error(request,"Please check your username or password!")
            # messages.error(request," Or you can try again later...")
            return redirect('login')
        
    return render(request, 'agentlogin.html')

def adminlogin(request):
    if request.method == 'POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('admin_dashboard') 
        else:
            messages.error(request,"Please check your username or password!")
            # messages.error(request," Or you can try again later...")
            return redirect('login')
        
    return render(request, 'adminlogin.html')

def index(request):
    return render(request,"home.html")

def logoutuser(request):
    logout(request)
    messages.success(request, "You were Logged out! Please Log in again")        
    return redirect('userlogin')

def user_dashboard(request):

    return render(request,"user_dashboard.html")

def create_ticket(request):
    return render(request,"create_ticket.html")