from django.urls import path
from adv_model_012 import views

urlpatterns =[
    path('display_info',views.display_info, name='display_info'),
    path('inheritance_details',views.inheritance_details, name='inheritance_details'),
    path('custom_manager',views.custom_manager, name='custom_manager'),
    path('proxy_model_inheritance',views.proxy_model_inheritance, name='proxy_model_inheritance'),
]
