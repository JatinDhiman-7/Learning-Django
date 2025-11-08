from django.urls import path
from .views import *

#Base URL=>>#https://127.0.0.1:80000/lmsapp/

urlpatterns=[
  path('home/',view_home),
  path('register/',view_register),
  path('login/',view_login),
  path('secure1/',view_secure1),
  path('secure2/',view_secure2),
  path('unsecure1/',view_unsecure1),
  path('unsecure2/',view_unsecure2),
]
