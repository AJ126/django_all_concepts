from django.urls import path
from adv_concepts_014 import views

urlpatterns =[
    path('show',views.show, name='show'),
    path('<int:id>/',views.update_data, name='update_data'),
    path('delete/<int:id>/', views.delete_data, name='delete_data'),
    path('pagination_view', views.pagination_view, name='pagination_view'),
    path('send_mail_view',views.send_mail_view,name='send_mail_view')
]
