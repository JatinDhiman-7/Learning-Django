from django.shortcuts import render
from SMS.models import *
from .forms import StudentForm,PaymentDetailsForm
from django.http import HttpResponse
# Create your views here.
def get_payment_details(request):
  if request.method=='GET':
    return render(request,'SMS/payment.html')
  elif request.method=='POST':
    sid=int(request.POST.get('txtSid',0))
    stu=Student.objects.get(id=sid)
    allpayment=stu.paymentdetails_set.all()
    d1={'payment':allpayment,'stu':stu}
    return render(request,'SMS/payment.html',context=d1)
    # allpayment=stu.paymentdetails_set.all()

def view_get_course_wise_Student(request):
  allcourses=Courses.objects.all()
  d1={'courses':allcourses}
  if request.method=='GET':
    c=Courses.objects.get(id=1)
    allstu=c.students.all()
    d1['cid']=c.id
    d1['cname']=c.name
    d1['students']=allstu
    return render(request,'SMS/student.html',context=d1)
  elif request.method=='POST':
    cid=int(request.POST.get('txtcid',0))
    c=Courses.objects.get(id=cid)
    d1['cid']=c.id
    d1['cname']=c.name
    allstu=c.students.all()
    d1['students']=allstu
    return render(request,'SMS/student.html',context=d1)

def view_student_frm(request):
  if request.method=='GET':
    frm_unbound=StudentForm()
    d1={'forms':frm_unbound}
    return render(request,'SMS/stufrm.html',context=d1)
  elif request.method=='POST':
    frm_bound=StudentForm(request.POST,files=request.FILES)
    if frm_bound.is_valid(): #Server Side Validation
       frm_bound.save()
       return HttpResponse('<h1>Record Save Successful<h1/>')
    else:
      d1={'forms':frm_bound}
      return render(request,'SMS/stufrm.html',context=d1)
    

def view_payment_details_frm(request):
  if request.method=='GET':
    frm_unbound=PaymentDetailsForm()
    d1={'forms':frm_unbound}
    return render(request,'SMS/payfrm.html',context=d1)
  elif request.method=='POST':
    frm_bound=PaymentDetailsForm(request.POST)
    if frm_bound.is_valid():
      frm_bound.save()
      return  HttpResponse('<h3>Payment Done<h3/>')
    else:
      frm_bound=PaymentDetailsForm(request.POST)
      d1={'form':frm_bound}
      render(request,'SMS/payfrm.html',context=d1)

def static(request):
  if request.method=='GET':
    return render(request,'SMS/statics.html')
  else:
    pass

def view_student_with_image(request,sid):
  stu=Student.objects.get(id=sid)
  d1={'stu':stu}
  return render(request,'SMS/stuimg.html',context=d1)