from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth import authenticate, login
from .models import User


# SIGNUP
def signup_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        role = request.POST.get("role")

        if User.objects.filter(username=username).exists():
            return HttpResponse("Username already exists")

        user = User.objects.create_user(
            username=username,
            password=password
        )
        user.role = role
        user.save()

        return redirect("login")

    return render(request, "signup.html")


# LOGIN
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        role = request.POST.get("role")

        user = authenticate(request, username=username, password=password)

        if user is None:
            return HttpResponse("Invalid username or password")

        if user.role != role:
            return HttpResponse("Role mismatch")

        login(request, user)

        if role == "doctor":
            return redirect("doctor_dashboard")
        else:
            return redirect("patient_dashboard")

    return render(request, "login.html")
