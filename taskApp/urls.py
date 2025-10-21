from django.urls import path
from .views import *


urlpatterns = [
    # URL for listing all tasks (GET)
    path('tasks/', TaskAPI.as_view(), name='task-list'),
    
    # URL for creating a new task (POST)
    path('tasks/', TaskAPI.as_view(), name='task-create'),
    
    # URL for updating an existing task (PUT) with dynamic task ID
    path('tasks/<int:id>/', TaskAPI.as_view(), name='task-update'),
    
    # URL for deleting a specific task (DELETE) with dynamic task ID
    path('tasks/<int:id>/', TaskAPI.as_view(), name='task-delete'),

    # URL for utility API for filtering tasks
    path('task_filtering/<str:incoming_status>/', FilterTasksAPI.as_view(), name='task-filter'),
]