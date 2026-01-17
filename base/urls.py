from django.urls import path
from .views import *

urlpatterns = [
    path('home',home,name='home'),
    path('add/',add,name='add'),
    path('update/<int:pk>/',update, name='update'),
    path('delete/<int:pk>/',delete,name='delete'),
    path('permanent-delete/<int:pk>/', permanent_delete, name='permanent_delete'),
    path('trash/delete-all/', delete_all_trash, name='delete_all_trash'),
    path('trash/restore-all/', restore_all_trash, name='restore_all_trash'),
    path('completed/<int:pk>/',completed,name='completed'),
    path('completed', completed_list, name='completed_list'),
    path('trash/',trash,name='trash'),
    path('restore/<int:pk>',restore,name='restore'),
    path('about/',about,name='about'),
    path('profile/',profile,name='profile'),
]