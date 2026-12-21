from django.contrib.auth import login
from django.shortcuts import redirect, render
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.http import JsonResponse
from django.http import HttpResponse
from django.contrib.auth.models import Group

from django.http import JsonResponse

from django.contrib.auth import get_user_model
from django.urls import reverse
User = get_user_model()
from django.shortcuts import render
from django.shortcuts import redirect



CustomUser = get_user_model()

# login and signup for customer
def format_phone(phone):
    phone = phone.replace(" ", "").strip()

    # Remove leading 0
    if phone.startswith("0"):
        phone = phone[1:]

    return phone

# signup for customer
def signup(request):
    if request.method == "POST":
        phone = request.POST.get("phone", "").strip()
        password = request.POST.get("password", "")

        phone = format_phone(phone)

        # ✅ Validate phone
        if not phone.isdigit() or len(phone) != 9:
            return JsonResponse({
                "status": "error",
                "message": "Phone number must be exactly 9 digits"
            })

        # ✅ Check if already exists
        if CustomUser.objects.filter(phone=phone).exists():
            return JsonResponse({
                "status": "error",
                "message": "Phone number already registered"
            })

        # ✅ Create user
        user = CustomUser.objects.create_user(
            username=phone,   # use phone as username
            phone=phone,
            password=password
        )

        # ✅ Add to group
        group = Group.objects.get(name='customer')
        user.groups.add(group)

        # ✅ Login user
        login(request, user)

        return JsonResponse({
            "status": "success",
            "message": "Signup successful!",
            "redirect": reverse('customer_dashboard')
        })

    return JsonResponse({
        "status": "error",
        "message": "Invalid request"
    })


# signup for customer in demo page
def signup_demo(request):
    if request.method == "POST":
        phone = request.POST.get("phone", "").strip()
        password = phone

        phone = format_phone(phone)

        # ✅ Validate phone
        if not phone.isdigit() or len(phone) != 9:
            return render(request, 'customer/dashboard_d.html', {
                'error': 'Phone number must be exactly 9 digits'
            })

        # ✅ Check if already exists
        if CustomUser.objects.filter(phone=phone).exists():
            return render(request, 'customer/dashboard_d.html', {
                'error': 'Phone number already registered - use it to Login'
            })


        # ✅ Create user
        user = CustomUser.objects.create_user(
            username=phone,   # use phone as username
            phone=phone,
            password=password
        )

        # ✅ Add to group
        group = Group.objects.get(name='customer')
        user.groups.add(group)

        # ✅ Login user
        login(request, user)

        # Direct to dashboard
        return redirect('customer_dashboard')

    return render(request, 'customer/dashboard_d.html', {
        'error': 'Invalid request'
    })



# Password reset
def reset_password(request):
    if request.method == "POST":
        phone = request.POST.get("phone", "").strip()

        phone = format_phone(phone)

        # ✅ Check if already exists
        if CustomUser.objects.filter(phone=phone).exists():

            user = CustomUser.objects.get(phone=phone)
            password = phone[:4]
            user.set_password(password)
            user.save()

            return render(request, 'customer/login_customer.html', {
                'phone': phone,
                'password': phone[:4]
            })
            
        else:
            return render(request, 'customer/login_customer.html', {
                'phone_notexist': "yes"
            })


        

# login for customer
def login_customer(request):
    if request.user.is_authenticated:
        return redirect('customer_dashboard')

    if request.method == "POST":
        phone = request.POST.get("phone", "").strip()

        phone = format_phone(phone)

        # Validate phone (must be 9 digits)
        if not phone.isdigit() or len(phone) != 9:
            return JsonResponse({
                "status": "error",
                "message": "Phone number must be exactly 9 digits"
            })

        try:
            user_obj = CustomUser.objects.get(phone=phone)
        except CustomUser.DoesNotExist:
            return JsonResponse({
                "status": "error",
                "message": "Invalid phone"
            })
        login(request, user_obj, backend='django.contrib.auth.backends.ModelBackend')
        return JsonResponse({
            "status": "success",
            "message": "Login successful!",
            "redirect": reverse('customer_dashboard')
        })

    return render(request, "customer/quick-login.html")



def customer_logout(request):
    logout(request)
    return redirect('login_page_customer')




def ping(request):
    return HttpResponse("OK")