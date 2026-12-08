from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from class_based_curd_010.models import *
# Create your views here.
class display_data(ListView):
    model = newData
    template_name = 'class_based_curd_010/newData_list.html'
    context_object_name = 'newData_list'
    # paginate_by = 10

    def get_queryset(self):
        return newData.objects.all()

class create_data(CreateView):
    model = newData
    fields =('name','address')

# in update view and delete view url we use /<slug:pk>/ insted of /<int:id>/ because class view bot support to <int:id>
class Update_data(UpdateView):
    model = newData
    fields =('name','address')

# for delete data we need to create template with name model_name_confirm_delete.html
class delete_data(DeleteView):
    model = newData
    success_url = reverse_lazy('display_data')
