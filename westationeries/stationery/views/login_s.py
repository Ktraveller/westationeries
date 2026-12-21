from django.contrib.auth import authenticate, login
from django.shortcuts import redirect, render
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.http import JsonResponse

from django.contrib.auth.decorators import login_required
from django.contrib.auth import update_session_auth_hash
from django.http import JsonResponse

from django.contrib.auth import get_user_model
from django.urls import reverse
User = get_user_model()
from django.views.decorators.csrf import csrf_exempt

from django.shortcuts import render
from django.shortcuts import redirect



CustomUser = get_user_model()

# login for stationary
def login_page_stationary(request):
    if request.method == "POST":
        stationary_id = request.POST.get("username", "").strip()
        password = request.POST.get("password", "").strip()

        user = authenticate(request, username=stationary_id, password=password)

        if user:
            if user.groups.filter(name='stationary').exists():
                login(request, user)
                return JsonResponse({
                    "status": "success",
                    "message": "Login successful! Welcome.",
                    "redirect_url": reverse('stationary_dashboard')  # use path name here
                })
            else:
                return JsonResponse({
                    "status": "error",
                    "message": "You do not have permission to login as stationary."
                })
        else:
            return JsonResponse({
                "status": "error",
                "message": "Invalid stationary ID or password."
            })

    # For GET requests, just render the template normally
    return render(request, "login_stationary.html")



# change password
@login_required
@csrf_exempt
def change_password(request):
    if request.method == "POST":
        old_password = request.POST.get("old_password", "").strip()
        new_password = request.POST.get("new_password", "").strip()

        user = request.user

        # Check old password
        if not user.check_password(old_password):
            return JsonResponse({
                "status": "error",
                "message": "Current password is incorrect"
            })

        # Validate new password (basic)
        if len(new_password) < 4:
            return JsonResponse({
                "status": "error",
                "message": "Password must be at least 4 characters"
            })

        # Set new password
        user.set_password(new_password)
        user.save()

        # Keep user logged in after password change
        update_session_auth_hash(request, user)

        return JsonResponse({
            "status": "success",
            "message": "Password changed successfully!"
        })

    return JsonResponse({
        "status": "error",
        "message": "Invalid request"
    })



# logout
def stationary_logout(request):
    logout(request)
    return redirect('login_page_stationary')
