"""
URL configuration for CetpaLive_Project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.http import HttpResponse
from django.shortcuts import render
from django.urls  import path,include
from . import settings
from django.conf.urls.static import static
def sum(request,a,b):
  return  HttpResponse("<h1>Hello! I am Calling Sum"+str(a+b)+" </h1>")
def mySub(request):
  return  HttpResponse("<h1>Hello! I am Calling Sub... </h1>")
def myMult(request):
  return  HttpResponse("<h1>Hello! I am Calling Mult... </h1>")
def myDiv(request):
  return  HttpResponse("<h1>Hello! I am Calling Div... </h1>")
def myCalc(request):
  a=int(request.POST.get('txtFirst',0))
  b=int(request.POST.get('txtSecond',0))
  if request.method=='GET':
    return render(request,'calc.html')
  elif request.method=='POST':
    if 'btnSum' in request.POST:
      res=a+b
    elif 'btnSub' in request.POST:
      res=a-b
    elif 'btnMult' in request.POST:
      res=a*b
    elif 'btnDiv' in request.POST:
      res=a/b
    elif 'btnRem' in request.POST:
      res=a%b

  dl={'a':a,'b':b,'res':res}
  return render(request,'calc.html',context=dl)
urlpatterns = [
    path('admin/', admin.site.urls),
    path('sum/<int:a>/<int:b>/',sum),#https://127.0.0.1:80000/sum/
    path('sub/',mySub),#https://127.0.0.1:80000/sub/
    path('Mult/',myMult),#https://127.0.0.1:80000/Mult/
    path('div/',myDiv),#https://127.0.0.1:80000/div/
    path('calc/',myCalc),#https://127.0.0.1:80000/div/
    path('emsapp/',include('EMS.Urls')),#https://127.0.0.1:80000/emsapp/
    path('smsapp/',include('SMS.urls')),#https://127.0.0.1:80000/smsapp/
    path('lmsapp/',include('LMS.urls')),#https://127.0.0.1:80000/lmsapp/
]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)