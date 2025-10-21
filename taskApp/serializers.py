from rest_framework import serializers
from .models import *

class TasksListingSerializer(serializers.ModelSerializer):
    class Meta:
        model = TasksModel
        fields = "__all__"