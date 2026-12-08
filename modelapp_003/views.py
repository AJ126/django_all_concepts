from django.shortcuts import render
from modelapp_003.models import *
# Create your views here.
def getdata(request):
    data_val = data.objects.all()
    d = {'data':data_val}
    return render(request,'modelapp_003\get_data.html',d)
