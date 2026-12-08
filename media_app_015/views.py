from django.shortcuts import render, redirect
from media_app_015.models import *
# Create your views here.
def upload_img_view(request):
    if request.method == 'POST':
        name = request.POST['name']
        image = request.FILES.get('image')
        if image:
            data = info(name=name, image=image)
            data.save()
            return redirect('upload_img_view')
    return render(request,'mediaApp/upload.html')
