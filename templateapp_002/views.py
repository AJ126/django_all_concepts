from django.shortcuts import render

# Create your views here.
def template(request):
    return render(request,'templateapp_002/temp.html')

def templateData(request):
    s = {'shiv':'har har mahadev'}
    return render(request,'templateapp_002/temp1.html',s)

def useCss(request):
    s = {'shiv':'har har mahadev'}
    return render(request,'templateapp_002/static_temp.html',s)