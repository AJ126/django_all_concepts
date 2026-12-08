from django.shortcuts import render
from django.http import HttpResponse
import datetime

# Create your views here.
def display(request):
    s = "<h1>welcome to django</h1>"
    return HttpResponse(s)

def currentdatetime(request):
    time = datetime.datetime.now()
    s = "<center><h1>current date and time is :"+str(time)+"</h1> \n <b>or</b> \n <h1>current date and time is :{}</h1></center>".format(time)
    return HttpResponse(s)