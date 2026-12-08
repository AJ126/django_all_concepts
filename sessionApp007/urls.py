from django.urls import path
from sessionApp007 import views

urlpatterns =[
    path('count_view',views.count_view, name='count_view'),
    path('name_view',views.name_view, name='name_view'),
    path('age',views.age_view, name='age'),
    path('gf',views.gf_view, name='gf'),
    path('result',views.result_view, name='result'),
    path('page_count', views.page_count, name ='page_count'),
]
