from django.shortcuts import render
from modelformapp_005.forms import *
from modelformapp_005.models import *

# Create your views here.
def show_model_form(request):
    if request.method=='POST':
        form = studentInfoForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = studentInfoForm()
    return render(request,'modelformapp_005\modelform.html',{'form':form})

# include fields
def include_fields_form(request):
    if request.method=='POST':
        form = inculdeForm(request.POST)
    else:
        form = inculdeForm()
    return render(request,'modelformapp_005\modelform.html',{'form':form})

#exculde fields
def exculde_fields_form(request):
    if request.method=='POST':
        form = exculdeForm(request.POST)
    else:
        form = exculdeForm()
    return render(request,'modelformapp_005\modelform.html',{'form':form})

#add form widgets
def form_widgets(request):
    if request.method=='POST':
        form = add_widget_into_form(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = add_widget_into_form()
    return render(request,'modelformapp_005\modelform.html',{'form':form})
