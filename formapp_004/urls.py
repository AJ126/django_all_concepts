from django.urls import path
from formapp_004 import views
urlpatterns =[
    path('form',views.display,name='form'),
    path('validate',views.validation,name='validate'),
    path('inbuilt_validate', views.inbuilt_validation, name="inbuilt_validate"),
    path('custom_validation', views.custom_validate, name="custom_validation"),
]
