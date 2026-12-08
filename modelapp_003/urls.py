from django.urls import path
from modelapp_003 import views
urlpatterns =[
    path('getdata/',views.getdata, name="getdata")
]
