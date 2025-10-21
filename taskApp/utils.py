
def TaskNameValidation(task_model_object):
    """
        This is a utility function to check if a task name already exists.
        Returns True if task name not exist and False if task name exists.
    """
    if not task_model_object.filter(is_completed = True).exists() or task_model_object.filter(is_completed = False).exists():
        return True
    else:
        return False