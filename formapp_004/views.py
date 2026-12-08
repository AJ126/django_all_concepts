from django.shortcuts import render
from formapp_004.forms import *
# Create your views here.
def display(request):
    if request.method =='POST':
        form = dataForm(request.POST)
        if form.is_valid():
            print('name..........................',form.cleaned_data['name'])
            print('address..........................',form.cleaned_data['address'])
            print('number..........................',form.cleaned_data['number'])
    else:
        form = dataForm()
    return render(request,'formapp_004\show_form.html',{'form':form})

def validation(request):
    if request.method =='POST':
        form = formValidation(request.POST)
        if form.is_valid():
            print('name..........................',form.cleaned_data['name'])
            print('address..........................',form.cleaned_data['address'])
    else:
        form = formValidation()
    return render(request,'formapp_004\show_form.html',{'form':form})

def inbuilt_validation(request):
    if request.method =='POST':
        form = validation_form(request.POST)
        if form.is_valid():
            print('name..........................',form.cleaned_data['name'])
            print('number..........................',form.cleaned_data['number'])
            print('message..........................',form.cleaned_data['message'])
    else:
        form = validation_form()
    return render(request,'formapp_004\show_form.html',{'form':form})

def custom_validate(request):
    if request.method =='POST':
        form = custom_validation(request.POST)
        if form.is_valid():
            print('name..........................',form.cleaned_data['name'])
            print('number..........................',form.cleaned_data['number'])
            print('address..........................',form.cleaned_data['address'])
    else:
        form = custom_validation()
    return render(request,'formapp_004\show_form.html',{'form':form})
