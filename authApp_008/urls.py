from django.urls import path
from authApp_008 import views

urlpatterns =[
    path('login', views.login, name='login'),
    path('register', views.register, name='register'),
    path('login_required',views.login_required, name='login_required'),
    path('logout',views.logout, name='logout'),
]
