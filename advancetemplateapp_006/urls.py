from django.urls import path
from advancetemplateapp_006 import views

urlpatterns =[
    path('temp_filter',views.temp_filter, name='temp_filter'),
    path('custom_filter', views.custom_filter, name='custom_filter'),
]
