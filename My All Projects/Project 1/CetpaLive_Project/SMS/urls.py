from django.urls import path
from .views import *
#base url =>https://127.0.0.1:80000/smsapp/
urlpatterns=[
  path('pay/',get_payment_details),
  path('stu/',view_get_course_wise_Student),#https://127.0.0.1:80000/smsapp/stu/
  path('stufrm/',view_student_frm),
  path('payfrm/',view_payment_details_frm),
  path('static/',static),
  path('stuimg/<int:sid>/',view_student_with_image)
]