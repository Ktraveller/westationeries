from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.shortcuts import redirect, render
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.contrib.auth import get_user_model

from stationery.models import StationaryProfile
User = get_user_model()

from django.contrib import messages
from django.shortcuts import render, get_object_or_404
from django.shortcuts import get_object_or_404, redirect



CustomUser = get_user_model()

# login for admin
def login_page_admin(request):
    if request.method == 'POST':
        identifier = request.POST.get('username').strip()
        password = request.POST.get('password').strip()
        user = None

        # Admin: first superuser
        admin_user = CustomUser.objects.filter(is_superuser=True).first()
        if admin_user and admin_user.username == identifier:
            user = authenticate(request, username=admin_user.username, password=password)

        if user:
            login(request, user)

            # redirect based on type
            if user.is_superuser:
                return redirect("admin_dashboard")
            
        else:
            messages.error(request, "Invalid credentials!")

    return render(request, "login_admin.html")



def reset_password_stationery(request):
    if request.method == "POST":
        stationary = request.POST.get("stationery_id", "").strip()

        stationary_profile = get_object_or_404(User, username=stationary)
        profile = get_object_or_404(StationaryProfile, user=stationary_profile)

        stationary_profile.set_password(stationary)
        stationary_profile.save()

        return render(request, 'stationary.html', { 
            'success': 'yes', 
            "user": stationary_profile,
            "profile": profile 
        })


def admin_logout(request):
    logout(request)
    return redirect('login_page_admin')
