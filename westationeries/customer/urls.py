from django.urls import path

from .views import c_activities, c_dashboard, login
from .views import payment


urlpatterns = [

    # login 
    path('', c_dashboard.quick_customer_home, name='login_page_customer'),
    path('1/login/', login.login_customer, name='customer_phone_login'),
    path('1/signup/', login.signup, name='signup_customer'),
    path('1/signup/demo/', login.signup_demo, name='signup_customer_demo'),
    path('1/reset/', login.reset_password, name='reset_customer_password'),
    
    path("ping/", login.ping),



    # customer site    
    path('1/dashboard/', c_dashboard.customer_dashboard, name='customer_dashboard'),
    path('1/dashboard/demo/', c_dashboard.customer_dashboard_demo, name='customer_dashboard_demo'),
    path('1/profile/', c_dashboard.profile, name='customer_profile'),
    path('1/help/', c_dashboard.help, name='customer_help'),
    path('1/payment/<str:activity>', c_dashboard.make_payment, name='payment'),

    path('1/submit_payment/', payment.submit_payment, name='submit_payment'),
    path('1/withdraw_request/', c_dashboard.withdraw_request, name='withdraw_request'),

    path('1/more-services/', c_dashboard.more_services, name='more_services'),
    path('1/implementation/', c_dashboard.implementation, name='implementation'),


    path('1/printing/', c_activities.printing, name='printing'),
    path('1/typing_editng/', c_activities.typing_editing, name='typing_editing'),
    
    path('1/preview-activity/<str:activity_id>/', c_activities.preview_activity, name='preview_activity'),
    path('1/delete-pending-activity/<str:activity_id>/', c_activities.delete_pending_activity, name='delete_pending_activity'),
    path('1/edit-activity/<str:activity_id>/', c_activities.edit_activity, name='edit_activity'),
    path('1/customer-activity-history/', c_activities.customer_activity_history, name='customer_activity_history'),
    path('1/download-processed-file/<int:file_id>/', c_activities.download_processed_file, name='download_customer_processed_file'),



    

    
    # logout
    path('1/logout/', login.customer_logout, name='customer_logout'),
]
