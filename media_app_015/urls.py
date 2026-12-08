from django.urls import path
from media_app_015 import views

urlpatterns = [
    path('upload_img_view',views.upload_img_view, name='upload_img_view'),
]
