from django.urls import path
from .views import *
#BASE URL ==>>>http://127.0.0.11:8000/emsapp/
urlpatterns=[
  path('home/',view_home),
  path('above/',view_above),
  path('dtl/',view_dtl)
]