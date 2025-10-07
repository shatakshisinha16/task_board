from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_board, name='task_board'),
    path('add/', views.add_task, name='add_task'),
    path('update/<int:pk>/', views.update_task, name='update_task'),
    path('delete/<int:pk>/', views.delete_task, name='delete_task'),
]
