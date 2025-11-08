from django.shortcuts import render
from django.http import HttpResponse
from EMS.models import Customer
# Create your views here.
def view_home(request):
  if request.method=='GET':
    return render(request,'EMS/home.html') 
  elif request.method=="POST":
    if "btnsave" in request.POST:
      e1=Customer() 
      e1.name=request.POST.get('txtname','NA')
      e1.age=request.POST.get('txtage','NA')
      e1.mobileno=request.POST.get('txtmobile','NA')
      e1.city=request.POST.get('txtcity','NA')
      e1.save()
      return HttpResponse('<h1>Record Inserted</h1>') 
    elif 'btnsearch' in request.POST:
       eid=int(request.POST.get('txtEid',0))
       emp=Customer.objects.get(id=eid)
       d1={'emp':emp}
       return render(request,'EMS/home.html',context=d1 )
    elif 'btnupdate' in request.POST:
      e1=Customer() 
      e1.id=request.POST.get('txtEid','NA')
      if Customer.objects.filter(id=e1.id).exists():
        e1.name=request.POST.get('txtname','NA')
        e1.age=request.POST.get('txtage','NA')
        e1.mobileno=request.POST.get('txtmobile','NA')
        e1.city=request.POST.get('txtcity','NA')
        e1.save()
        return HttpResponse('<h1>Record Updated !!</h1>')
    elif 'btndelete' in request.POST:
      e1=Customer() 
      e1.id=request.POST.get('txtEid','NA')
      Customer.objects.filter(id=e1.id).delete()
      return HttpResponse('<h1>Record Updated !!</h1>')
    elif 'btnshowall' in request.POST:
      allemp=Customer.objects.all()
      d1={'employees':allemp}
      return render(request,'EMS/home.html',context=d1)
      






def view_above(request):
  return render(request,'EMS/about.html')
#  return HttpResponse('<h1>Welcome to above page</h1>')
class Employee:
  def __init__(self):
    self.name=''
    self.age=0
    self.mobileno=''
    self.city=''
def get_N_Customer(N):
  list=[]
  for i in range(1,N+1):
    cus=Employee()
    cus.name='Priyanshu'+str(i)
    cus.age=19+i
    cus.mobileno='8171958099'+str(i)
    cus.city='Noida'+str(i)
    list.append(cus)
  return list
def view_dtl(request):
  cusno=int(request.POST.get('txtNo',0))
  print('CUSNO==>>',cusno)
  customer=get_N_Customer(cusno)
  dic={'customer':customer}
  return render(request,'EMS/dtl.html',context=dic)