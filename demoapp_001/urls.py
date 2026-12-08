from django.urls import path
from demoapp_001 import views

urlpatterns =[
    path('display',views.display, name="display"),
    path('current_time',views.currentdatetime, name="current_time"),
]