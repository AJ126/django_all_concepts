from django.urls import path
from middleware_app_013 import views

urlpatterns = [
    path('display_middleware',views.display_middleware, name="display_middleware"),
]
