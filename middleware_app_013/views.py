from django.shortcuts import render

# Create your views here.
def display_middleware(request):
    return render(request,'middleware/show_info.html')
