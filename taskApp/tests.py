# tests/test_api.py
from django.test import TestCase
from rest_framework import status
from rest_framework.test import APIClient
from .models import TasksModel


# Tests for CRUD Operation APIs
class TaskAPITestCase(TestCase):
    def setUp(self):
        """Set up the initial test data"""
        # Initialize the test client
        self.client = APIClient()
        # Create a sample task for testing
        self.task_data = {'title': 'Test Task', 'description': 'Test Description'}
        self.task = TasksModel.objects.create(**self.task_data)

    def test_create_task(self):
        """Test for creating a new task via POST"""
        url = '/api/tasks/'  # Adjust this based on your API URL pattern
        data = {'task_name': 'New Task', 'description': 'New Description'}
        response = self.client.post(url, data, format='json')
        print("in create: ",self.task.title)
        # Check if the response status is 201 (created)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        
        # Check if the task was actually created in the database
        self.assertEqual(TasksModel.objects.count(), 2)
        self.assertEqual(TasksModel.objects.last().title, 'New Task')

    def test_list_tasks(self):
        """Test for listing all tasks via GET"""
        url = '/api/tasks/'
        response = self.client.get(url, format='json')
        print("in get: ",self.task.title)
        # Check if the response status is 200 (OK)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Check if the task data is in the response
        self.assertIn('data', response.data)
        self.assertEqual(len(response.data['data']), 1)  # Only one task should be there initially
    
    def test_update_task(self):
        """Test for updating a task via PUT"""
        url = f'/api/tasks/{self.task.id}/'
        data = {'task_name': 'Updated Task', 'description': 'Updated Description'}
        response = self.client.put(url, data, format='json')
        
        # Check if the response status is 200 (OK)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Check if the task is updated in the database
        self.task.refresh_from_db()
        self.assertEqual(self.task.is_completed, True)

    def test_filter_task(self):
        """ Tests for filtering tasks """
        self.task.is_completed = True
        self.task.save()
        url = "/api/task_filtering/true/"
        response = self.client.get(url, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        print("count: ", TasksModel.objects.filter(is_completed = True).count())
        self.assertEqual(TasksModel.objects.filter(is_completed = True).count(), 1)

    def test_delete_task(self):
        """Test for deleting a task via DELETE"""
        url = f'/api/tasks/{self.task.id}/'
        response = self.client.delete(url, format='json')
        
        # Check if the response status is 200 (OK)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Check if the task was deleted
        self.assertEqual(TasksModel.objects.count(), 0)