from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'home.html')

def imp_notes(request):
    return render(request,'imp_notes.html')
