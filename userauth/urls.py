from django.urls import path
from .views import *

urlpatterns = [
    path('',register,name='register'),
    path('login/',login_,name='login'),
    path('logout/',logout_,name='logout'),
    path('forget/',forget_pass,name='forget_pass'),
    path('newpassword/',new_pass,name='new_pass'),
]