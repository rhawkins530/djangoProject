from django.urls import path
from . import views

app_name = 'todo'

urlpatterns = [
    path('', views.task_list, name='task_list'),
    path('new/', views.new_task, name='new_task'),
    path('edit/<int:task_id>/', views.edit_task, name='edit_task'),
]