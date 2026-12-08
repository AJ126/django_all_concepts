from django.urls import path
from ormapp_011 import views
urlpatterns =[
    path('orm_data',views.orm_data, name='orm_data'),
]
