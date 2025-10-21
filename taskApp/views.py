from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from .models import *
from rest_framework import status
from .serializers import *
import json
from .utils import *

# Create your views here.

# Project and Comments by Me

"""
    Tasks:
    1. Add a new task
    2. List all tasks
    3. Mark a task as completed
    4. Delete a task
"""

class TaskAPI(APIView):
    # Here when doing for production it should be IsAuthenticated, but for now i have used AllowAny which is basically used to create Public APIs i.e APIs with no authentication.
    # IsAuthenticated uses Middlewares to Authenticate coming requests and is Properly Authenticated then only Processing happens.
    permission_classes = [AllowAny,] 

    """ For handling invalid task ids we can use get_object_or_404() which handles the issue more gracefully
        but for this task i have handles it using try/except """

    def post(self, request):
        """
            Params: None
            Description: This API accepts data from client(in JSON) and then processes the request and creates new Task.
            Validations: Checks if a task name already exists.
        """

        context = {}
        data = request.data
        # Assuming data is sent using these keys from frontend
        task_name = data.get("task_name", None)
        description = data.get("description", None)


        # First i have applied a small validation which will check if the task_name is coming null or not.
        if task_name is None:
            context["message"] = "Please enter task name first."
            return Response(context, status=status.HTTP_400_BAD_REQUEST)
        

        # Here i have added a validation which basically checks if a task name already exists or not, now i have checked for both cases that is for is_completed = True and is_completed = False. 
        try:
            baseTaskObject = TasksModel.objects.filter(title=task_name)
            if TaskNameValidation(baseTaskObject):
                # .create() returns the newly created object/record so i have stored it in a variable for future use.
                task = TasksModel.objects.create(title=task_name, description=description)
                
                context["message"] = "Task created Successfully!"
                return Response(context, status=status.HTTP_201_CREATED)
            else:
                context["message"] = "Task already exists, either it is completed or in process. Failed to Create new task."
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        except:
            context["msg"] = "Unexpected error occurred."
            return Response(context, status=status.HTTP_400_BAD_REQUEST)
        
    def get(self, request):
        """
            Params: None
            Description: This API Returns all the task data.
            Validations: None
        """
        context = {}
        try:
            # TasksListingSerializer() will serialise all the data making it compatible for Response.
            # .order_by('-id') will basically change ordering style from ascenidng to descending based on ID so the newly created tasks will appear at top.
            context["data"] = TasksListingSerializer(TasksModel.objects.all().order_by('-id'), many=True).data
            return Response(context, status=status.HTTP_200_OK)
        except:
            context["msg"] = "Unexpected error occurred."
            return Response(context, status=status.HTTP_400_BAD_REQUEST)
        
    def put(self, request, id):
        """
            Params: Task ID
            Description: This is a updating API which accepts task ID from frontend and then updates the records is_completed Fields of the fetched record.
            Validations: None
        """
        context = {}
        try:
            # .get() will get the record based on id, then the is_completed flag will be updated and saved.
            task = TasksModel.objects.get(id=id)
            task.is_completed = True
            task.save()
            context["msg"] = "Task Status Updated Successfully."
            return Response(context, status=status.HTTP_200_OK)
        except TasksModel.DoesNotExist:
            context["msg"] = "Task Does not Exist."
            return Response(context, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id):
        """
            Params: Task ID
            Description: This is a deleting API which accepts task ID from frontend and then deleted the record.
            Validations: None
        """
        context = {}
        try:
            task = TasksModel.objects.get(id=id)
            task.delete()
            context["msg"] = "Task deleted Successfully."
            return Response(context, status=status.HTTP_200_OK)
        except TasksModel.DoesNotExist:
            context["msg"] = "Task does not Exist."
            return Response(context, status=status.HTTP_400_BAD_REQUEST)
        

# Extra Utility API for Filtering based on status
class FilterTasksAPI(APIView):
    permission_classes = [AllowAny,]

    def get(self, request, incoming_status):
        """
            Params: Status parameter(String)
            Description: This is a utility api for filtering tasks on the basis of chosen status, assuming there are two status that is completed/pending.
            Validation: None
        """
        context = {}
        try:
            # i have used .strip() to remove receeding and preceeding white spaces and also .lower() to convert the string into lower to avoid case sensitivity issues.
            filter_status = True if incoming_status.strip().lower() == "true" else False
            tasks = TasksModel.objects.filter(is_completed = filter_status).order_by('-id')
            context["data"] = TasksListingSerializer(tasks, many=True).data
            return Response(context, status=status.HTTP_200_OK)
        except:
            context["msg"] = "Unexpected error occurred."
            return Response(context, status=status.HTTP_400_BAD_REQUEST)