from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.http import JsonResponse
import json

def login_api(request):
    if request.method == "POST":
        data = json.loads(request.body)
        user = authenticate(username=data['username'], password=data['password'])

        if user:
            login(request, user)
            return JsonResponse({"msg": "Login success"})
        return JsonResponse({"msg": "Invalid login"})

def home(request):
    return render(request, 'login.html')

def login_page(request):
    return render(request, 'login.html')

def register_api(request):
    if request.method == "POST":
        data = json.loads(request.body)

        if User.objects.filter(username=data['username']).exists():
            return JsonResponse({"msg": "Username already exists ❌"})

        User.objects.create_user(
            username=data['username'],
            email=data['email'],
            password=data['password']
        )

        return JsonResponse({"msg": "Registered successfully ✅"})
def register_page(request):
    return render(request, 'register.html')
def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("register")

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()

        messages.success(request, "Registration successful")
        return redirect("login")

    return render(request, "register.html")

def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("home")  # change to your page
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "login.html")