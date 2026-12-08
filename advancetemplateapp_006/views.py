from django.shortcuts import render
import datetime

# Create your views here.
def temp_filter(request):
    s ='har har mahadev'
    t = datetime.datetime.now()
    return render(request,'advTemplate/temp_filter.html',{'s':s,'t':t})

def custom_filter(request):
    s = 'this is a custome filter'
    m = 'om namaha shivay'
    return render(request,'advTemplate/custom_filter.html',{'s':s,'m':m})
