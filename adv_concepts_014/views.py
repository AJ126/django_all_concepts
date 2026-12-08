from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator  import Paginator, EmptyPage, PageNotAnInteger
from django.core.mail import send_mail
from django.contrib import messages
from django.http import HttpResponse
from adv_concepts_014.models import *
from adv_concepts_014.forms import *
# Create your views here.
def show(request):
    data = studentData.objects.all()
    return render(request,'advConcepts/show.html',{'data':data})
# below two methods call from model
def update_data(request,id):
    # get_object_or_404 is used to get object if object is not getting the showing error
    data = get_object_or_404(studentData, id=id)
    if request.method=='POST':
        form = studentDataForm(request.POST, instance=data)
        if form.is_valid():
            form.save()
            return redirect('show')
    else:
        form = studentDataForm(instance=data)
    return render(request,'advConcepts/edit_data.html',{'form':form})

def delete_data(request, id):
    data = get_object_or_404(studentData, id=id)
    data.delete()
    return redirect('show')

# pagination
def pagination_view(request):
    data = studentData.objects.all()
    paginator=Paginator(data, 2)
    page_number = request.GET.get('page')
    try:
        data = paginator.page(page_number)
    except PageNotAnInteger:
        data = paginator.page(1)
    except EmptyPage:
        data = paginator.page(paginator.num_pages)
    return render(request,'advConcepts/pagination_view.html',{'data':data})

# send mail functionality
def send_mail_view(request):
    if request.method =='POST':
        subject = request.POST['subject']
        message = request.POST['message']
        from_email = 'aj.onlineuse88@gmail.com'
        reciver = request.POST['reciver']
        recipient_list = [reciver]
        send_mail(subject, message, from_email, recipient_list)
        messages.success(request, 'Email sent successfully!')
        return redirect('send_mail_view')
    return render(request,'advConcepts/send_mail.html')
