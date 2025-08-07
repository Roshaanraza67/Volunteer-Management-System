from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing_page, name='landing'),
    path('login/', views.login_page, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('register-volunteer/', views.register_volunteer, name='register_volunteer'),
    path('create-event/', views.create_event, name='create_event'),
    path('all-volunteers/', views.all_volunteers, name='all_volunteers'),
    path('all-events/', views.all_events, name='all_events'),
    path('event/<int:event_id>/', views.event_detail, name='event_detail'),
]
