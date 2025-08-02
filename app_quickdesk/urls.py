from django.contrib import admin
from django.urls import path
from app_quickdesk import views
urlpatterns = [
    path('', views.index, name='index'),
    path('userlogin/', views.userlogin, name='userlogin'),
    path('agentlogin/', views.agentlogin, name='agentlogin'),
    path('adminlogin/', views.adminlogin, name='adminlogin'),
    path('user_dashboard/', views.user_dashboard, name='user_dashboard'),
    path('logoutuser/', views.logoutuser, name='logoutuser'),
    path('create_ticket/', views.create_ticket, name='create_ticket'),

    ]