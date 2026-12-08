from django.shortcuts import render
from ormapp_011.models import *
# Create your views here.
def orm_data(request):
    get =  ormdata.objects.get(id=1)
    all = ormdata.objects.all()
    print("query...............",all.query)
    filter = ormdata.objects.filter(name='shiva')
    data ={'get':get,'all':all,'filter':filter}
    return render(request,'ormApp/get_data.html',{'data':data})
