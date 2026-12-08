from django.urls import path
from class_based_curd_010 import views
urlpatterns =[
    path('display_data',views.display_data.as_view(), name="display_data"),
    path('create_data',views.create_data.as_view(), name="create_data"),
    path('Update_data/<slug:pk>/', views.Update_data.as_view(), name='Update_data'),
    path('delete_data/<slug:pk>/', views.delete_data.as_view(), name='delete_data'),
]
