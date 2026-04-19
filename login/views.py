from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User

def home_view(request):
    return render(request, 'home.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'login.html', {'error': 'Login yoki parol xato'})

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('home')


def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm = request.POST.get('confirm')

        if password != confirm:
            return render(request, 'register.html', {'error': 'Parollar mos emas'})

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'Username band'})

        user = User.objects.create_user(username=username, password=password)
        login(request, user)   # avtomatik login
        return redirect('home')

    return render(request, 'register.html')