from django.urls import path
from modelformapp_005 import views

urlpatterns =[
    path('model_form',views.show_model_form, name="model_form"),
    path('include_form',views.include_fields_form, name="include_form"),
    path('exculde_form',views.exculde_fields_form, name="exculde_form"),
    path('form_widgets',views.form_widgets, name='form_widgets'),
]
