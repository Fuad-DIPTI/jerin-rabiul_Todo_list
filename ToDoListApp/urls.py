from django.urls import path
from ToDoListApp import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    path('register/', views.registerPage, name='register'),
    path('login/', views.loginPage, name='login'),
    path('logout/', views.logoutPage, name='logout'),

    path('profile/', views.profile, name='profile'),

    path('task/create/', views.create_task, name='create-task'),
    path('task/<int:pk>/', views.task_detail, name='task-detail'),
    path('task/<int:pk>/update/', views.update_task, name='update-task'),
    path('task/<int:pk>/delete/', views.delete_task, name='delete-task'),
    path('task/<int:pk>/toggle/', views.toggle_status, name='toggle-status'),
]