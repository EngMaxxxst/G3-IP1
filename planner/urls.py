from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('study-tasks/', views.tasks, name='study_tasks'),
    path('add-task/', views.add_task, name='add_task'),
    path('edit-task/<int:id>/', views.edit_task, name='edit_task'),
    path('delete-task/<int:id>/', views.delete_task, name='delete_task'),
    path('academic-progress/', views.academic_progress, name='academic_progress'),
    path('profile/', views.profile, name='profile'),
    path('subjects/', views.subjects, name='subjects'),
    path('add-subject/', views.add_subject, name='add_subject'),
    path('edit-subject/<int:id>/', views.edit_subject, name='edit_subject'),
    path('delete-subject/<int:id>/', views.delete_subject, name='delete_subject'),
    path('logout/', views.logout_view, name='logout'),
]