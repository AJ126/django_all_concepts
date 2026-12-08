"""
URL configuration for django_all_concepts project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from home import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home, name='home'),
    path('imp_notes',views.imp_notes, name='imp_notes'),
    path('demoapp/',include('demoapp_001.urls')),
    path('templateapp/', include('templateapp_002.urls')),
    path('modelapp/', include('modelapp_003.urls')),
    path('formapp/', include('formapp_004.urls')),
    path('modelformapp/', include('modelformapp_005.urls')),
    path('advtemplateapp/',include('advancetemplateapp_006.urls')),
    path('sessionapp/',include('sessionApp007.urls')),
    path('authapp/',include('authApp_008.urls')),
    path('fun_based_curd_app/',include('fun_based_curd_009.urls')),
    path('class_based_curd_app/',include('class_based_curd_010.urls')),
    path('ormApp/',include('ormapp_011.urls')),
    path('advModelApp/',include('adv_model_012.urls')),
    path('middlewareApp/',include('middleware_app_013.urls')),
    path('advConceptApp/',include('adv_concepts_014.urls')),
    path('mediaApp/',include('media_app_015.urls')),
]
