from django.urls import path
from fun_based_curd_009 import views
urlpatterns =[
    path('get_data',views.getData, name="get_data"),
    path('addData',views.addData, name="addData"),
    path('updateData/<int:id>/',views.updateData, name="updateData"),
    path('deleteData/<int:id>/',views.deleteData, name="deleteData"),
    path('adddataForm',views.adddataForm, name="adddataForm"),
    path('updateDataForm/<int:id>/',views.updateDataForm, name="updateDataForm"),
]
