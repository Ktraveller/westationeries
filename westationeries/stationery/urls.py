from django.urls import path

from stationery.views import login_s
from stationery.views import nav_bar, nav_bar, notifications, s_activities, s_activities, s_dashboard, s_payments

urlpatterns = [
    # stationary site
    path('', login_s.login_page_stationary, name='login_page_stationary'),
    path('2/dashboard/', s_dashboard.stationary_dashboard, name='stationary_dashboard'),
    path('2/activities/', s_activities.stationary_activities, name='stationary_activities'),

    # other stationary pages
    path('2/preview_activity/<str:activity_id>/', s_activities.preview_stationary_activity, name='preview_stationary_activity'),
    path('2/process_activity/<str:activity_id>/', s_activities.process_activity, name='process_activity'),
    path('2/download_all_files/<str:activity_id>/', s_activities.download_all_files, name='download_all_files'),
    path('2/send_costs/', s_activities.send_cost, name='send_cost'),
    path('2/accept_activity/<str:activity_id>/', s_activities.accept_activity, name='accept_activity'),
    path('2/decline_activity/<str:activity_id>/', s_activities.decline_activity, name='decline_activity'),
    path('2/received-notifications/', nav_bar.notifications, name='stationary_notifications'),
    path('2/user/', nav_bar.user, name='stationary_user'),
    
    # payments
    path('2/payments/', s_payments.payments_list, name='stationary_payments'),
    path('2/payments-delete/', s_payments.delete_all_payments, name='stationary_delete_all_payments'),

    # Notifications
    path('2/notifications/', notifications.get_notifications, name='get_notifications'),
    path('2/notifications/read/', notifications.mark_notification_read, name='mark_notification_read'),
    path("2/notifications/delete/", notifications.delete_notification, name="delete_notification"),


    # Credentials
    path('2/change-password/', login_s.change_password, name='change_password'),
    path('2/logout/', login_s.stationary_logout, name='stationary_logout'),
]