from django.db import models

# Create your models here.

class BaseModel(models.Model):
    """
        This is a Base Model which acts like a template for other Models.
        When this model is inherited in other models then the fields defined in this model will automatically get added in child models.
    """
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        abstract = True

class TasksModel(BaseModel):
    """
        In this model we have inherited BaseModel which will be used to create created_at field.
        This Approach saves lot of time and efforts while dealing with repeated fields accross all models
    """
    title = models.CharField(max_length=100, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    is_completed = models.BooleanField(default=False)

    # verbose_name_plural changes the name of table in Django Admin Panel to given value
    class Meta:
        verbose_name_plural = "Task Model"

    # This is just string representation of the records which i always use to quickly pin point the record in model
    def __str__(self):
        return self.title