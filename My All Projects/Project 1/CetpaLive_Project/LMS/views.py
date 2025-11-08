from django.shortcuts import render

# Create your views here.
def view_home(request):
   if request.method=='GET':
     return  render(request,'LMS/home.html')

def view_register(request):
   return  render(request,'LMS/register.html')

def view_login(request):
   return  render(request,'LMS/login.html')

def view_secure1(request):
   return  render(request,'LMS/secure1.html')

def view_secure2(request):
   return  render(request,'LMS/secure2.html')

def view_unsecure1(request):
   return  render(request,'LMS/unsecure1.html')

def view_unsecure2(request):
   return  render(request,'LMS/unsecure2.html')