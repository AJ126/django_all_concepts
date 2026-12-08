from django.shortcuts import render, redirect
from django.contrib import messages
from fun_based_curd_009.models import *
from fun_based_curd_009.forms import *

# Create your views here.
def getData(request):
    data = bhaktalist.objects.all()
    return render(request,'funCurdApp/get_data.html',{'data':data})

def addData(request):
    if request.method=='POST':
        name = request.POST['name']
        address = request.POST['address']
        contact = request.POST['contact']
        data = bhaktalist.objects.create(name = name,address = address, contact = contact)
        if data:
            return redirect('get_data')
        else:
            messages.info(request,'Something is wrong please try again ')
    return render(request,'funCurdApp/adddata.html')

def updateData(request, id):
    data = bhaktalist.objects.get(id=id)
    if request.method =='POST':
        data.name = request.POST['name']
        data.address = request.POST['address']
        data.contact = request.POST['contact']
        data.save()
        return redirect('get_data')
    return render(request,'funCurdApp/updatedata.html',{'data':data})

def deleteData(request, id):
    data = bhaktalist.objects.get(id=id)
    data.delete()
    return redirect('get_data')

# perform add update delete operation using django form
def adddataForm(request):
    title ='Add new'
    if request.method=='POST':
        form = bhaktalistForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('get_data')
        else:
            messages.info('Something is wrong, please try again')
    else:
        form = bhaktalistForm()
    return render(request,'funCurdApp/addDataForm.html',{'form':form,'title':title})

def updateDataForm(request, id):
    title = 'Update'
    data = bhaktalist.objects.get(id=id)
    if request.method =='POST':
        form = bhaktalistForm(request.POST, instance=data)
        if form.is_valid():
            form.save()
            return redirect('get_data')
        else:
            messages.info('Something is wrong, please try again')
    else:
        form=bhaktalistForm(instance=data)
    return render(request,'funCurdApp/addDataForm.html',{'form':form,'title':title})
