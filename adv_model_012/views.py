from django.shortcuts import render
from adv_model_012.models import *

# Create your views here.
def display_info(request):
    model = False
    custom = False
    proxy = False
    data = None
    return render(request,'advModelApp/display.html',{'data':data, 'model':model,'custom':custom,'proxy':proxy})

def inheritance_details(request):
    model = True
    custom = False
    proxy = False
    data = None
    return render(request,'advModelApp/display.html',{'data':data, 'model':model,'custom':custom,'proxy':proxy})

def custom_manager(request):
    model = False
    custom = True
    proxy = False
    data = checkModelManager.objects.get_ordered_name()
    #data = checkModelManager.objects.get_name_startwith_s()
    return render(request,'advModelApp/display.html',{'data':data, 'model':model,'custom':custom,'proxy':proxy})

def proxy_model_inheritance(request):
    model = False
    custom = False
    proxy = True
    data = newData.objects.all()
    return render(request,'advModelApp/display.html',{'data':data, 'model':model,'custom':custom,'proxy':proxy})
