from django.urls import path

from staff.views import login_staff
from staff.views import admin_nav_bar, dashboard, customers, activities, stationaries, payments


urlpatterns = [

    # login 
    path('', login_staff.login_page_admin, name='login_page_admin'),

    # admin site
    path('9/dashboard/', dashboard.admin_dashboard, name='admin_dashboard'),
    path('9/activities/', activities.admin_activities, name='admin_activities'),
    path('9/preview_activity/<str:activity_id>/', activities.preview_activity, name='admin_preview_activity'),
    path('9/delete_activity/<str:activity_id>/', activities.delete_activity, name='admin_delete_activity'),
    path('9/stationaries/', stationaries.admin_stationaries, name='admin_stationaries'),
    path('9/payments/', payments.payments_list, name='admin_payments'),
    path('9/payments-delete/', payments.delete_all_payments, name='delete_all_payments'),


    # other admin pages
    path('9/register_stationary/', stationaries.register_stationary, name='register_stationary'),
    path('9/save_stationary/', stationaries.save_stationary, name='save_stationary'),
    path('9/register_validation/', stationaries.register_validation, name='register_validation'),

    path('9/preview_stationary/<str:username>/', stationaries.preview_stationary, name='preview_stationary'),
    path('9/delete_stationary/<str:username>/', stationaries.delete_stationary, name='admin_delete_stationary'),

    path('9/customers/', customers.admin_customers, name='admin_customers'),
    path('9/preview_customer/<int:user_id>/', customers.preview_customer, name='preview_customer'),
    path('9/notifications/', admin_nav_bar.admin_notifications, name='admin_notifications'),
    path('9/activity/mark-pending/', activities.mark_activity_pending, name='mark_pending'),
    path('9/activity/delete-notification/', activities.delete_notifications, name='admin_delete_notification'),
    path('9/user/', admin_nav_bar.admin_user, name='admin_user'),
    path('9/stationery/reset/', login_staff.reset_password_stationery, name='reset_password_stationery'),

  


    

    
    # logout
    path('9/logout/', login_staff.admin_logout, name='admin_logout'),

]
