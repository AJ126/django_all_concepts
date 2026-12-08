from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def count_view(request):
    data = 'using local session'
    if 'count' in request.COOKIES:
        new_count = int(request.COOKIES['count'])+1
    else:
        new_count = 1
    response = render(request,'sessionApp/count.html',{'count':new_count,'data':data})
    response.set_cookie('count',new_count)
    return response

def name_view(request):
    return render(request,'sessionApp/name.html')

def age_view(request):
    name = request.GET['name']
    response = render(request,'sessionApp/age.html',{'name':name})
    response.set_cookie('name',name)
    return response

def gf_view(request):
    age = request.GET['age']
    name = request.COOKIES['name']
    response = render(request,'sessionApp/gf.html',{'name':name})
    response.set_cookie('age',age)
    return response

def result_view(request):
    name = request.COOKIES['name']
    age = request.COOKIES['age']
    gf = request.GET['gf']
    response = render(request,'sessionApp/result.html',{'name':name,'age':age,'gf':gf})
    response.set_cookie('gf',gf)
    return response

# session using session database
def page_count(request):
    data = 'session data come from databse session table'
    count = request.session.get('count',0)
    new_count = count +1
    request.session['count'] = new_count
    print("expiry age (time)..............",request.session.get_expiry_age())
    print("expiry date..............",request.session.get_expiry_date())
    return render(request,'sessionApp\count.html',{'count':new_count,'data':data})
