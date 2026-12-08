from django.urls import path
from templateapp_002 import views
urlpatterns =[
    path('template', views.template, name='template'),
    path('template_data', views.templateData, name='template_data'),
    path('static_temp', views.useCss, name='static_temp'),
]