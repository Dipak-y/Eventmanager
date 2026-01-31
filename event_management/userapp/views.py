from django.shortcuts import render, redirect
from django.contrib.auth.models import User, auth
from django.contrib import messages

def user(request):
    if request.user.is_authenticated:
        if request.user.is_superuser:
            messages.info(request, "You are already logged in as an administrator.")
            return redirect('/admin/')
        else:
            messages.info(request, "You are already registered and logged in.")
            return redirect('index')
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirmpassword = request.POST.get('confirmpassword')
        
        if password == confirmpassword:
            if User.objects.filter(username=username).exists():
                messages.warning(request, "Username already taken")
                return redirect('register')
            elif User.objects.filter(email=email).exists():
                messages.warning(request, "Email already taken")
                return redirect('register')
            else:
                user_reg = User.objects.create_user(username=username, email=email, password=password)
                user_reg.save()
                messages.success(request, "Account created successfully! Please login.")
                return redirect('login')
        else:
            messages.error(request, "Passwords do not match")
            return redirect('register')

    return render(request, 'reg.html')

def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = auth.authenticate(username=username, password=password)
        if user is not None:
            auth.login(request, user)
            if user.is_superuser:
                messages.success(request, f"Welcome Administrator, {username}!")
                return redirect('/admin/')
            messages.success(request, f"Welcome back, {username}!")
            return redirect('index')
        else:
            messages.error(request, "Invalid username or password")
            return redirect('login')
        
    return render(request, 'log.html')

def logout(request):
    auth.logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('index')

