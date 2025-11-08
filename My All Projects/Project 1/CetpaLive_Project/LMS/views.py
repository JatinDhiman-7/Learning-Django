from django.shortcuts import render
from django.contrib.auth.forms import UserCreationForm
from django.http import HttpResponse
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required

# Create your views here.
def view_home(request):
     return  render(request,'LMS/home.html')

def view_register(request):
   if request.method=='GET':
     frm_unbound=UserCreationForm()
     d1={'forms':frm_unbound}
     return render(request,'LMS/register.html',context=d1)
   elif request.method=='POST':
     frm_bound=UserCreationForm(request.POST)
     if frm_bound.is_valid():
        frm_bound.save()
        return HttpResponse('<h1>User Created Successfully!!</h1>')
     else:
        frm_bound=UserCreationForm(request.POST)
        d1={'forms':frm_bound}
        return render(request,'LMS/register.html',context=d1)


def view_login(request):
   if request.method=='GET':
     return  render(request,'LMS/login.html')
   elif request.method=="POST":
      u_name=request.POST.get('txtUsername','NA')
      u_passwd=request.POST.get('txtPassword','NA')
      u=authenticate(request,username=u_name,password=u_passwd)
      if u is not None:
         login(request,user=u)
         return render(request,'LMS/home.html')
         # return HttpResponse('<h1>Login Successful !!<h1/>')
      else:
         return render(request,'LMS/login.html')
         # return HttpResponse('<h1>Login Failed!!<h1/>')
      
def view_logout(request):
   logout(request=request)
   return render(request,'LMS/logout.html')
@login_required(login_url='login')
def view_secure1(request):
   return  render(request,'LMS/secure1.html')

def view_secure2(request):
   return  render(request,'LMS/secure2.html')

def view_unsecure1(request):
   return  render(request,'LMS/unsecure1.html')

def view_unsecure2(request):
   return  render(request,'LMS/unsecure2.html')