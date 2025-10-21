********** Setup Instructions **********
This is a Django Application with Django REST Framework for API creation.

Steps for setting up django project
1. Clone the project folder as it is.
2. Activate the virtual envireonment and install dependencies mentioned in requirements.txt
3. Open command prompt where manage.py file is located and run "python manage.py runserver" to run local django development server.
4. To run the tests please run "python manage.py test" command.


-----------------------------------------------------------------------------------------------------------------------------------


***** Sample API request/response *****
For this i have used Postman 

REQUEST:
url: http://localhost:8000/api/tasks/
method: post
body:
{
  "task_name": "Buy Groceries",
  "description": "Milk, Eggs, Bread"
}

RESPONSE:
{
    "message": "Task created Successfully!"
}



REQUEST:
url: http://localhost:8000/api/tasks/
method: get


RESPONSE:
{
    "data": [
        {
            "id": 1,
            "created_at": "2025-10-21T19:56:17.590220+05:30",
            "title": "Buy Groceries",
            "description": "Milk, Eggs, Bread",
            "is_completed": false
        }
    ]
}


-----------------------------------------------------------------------------------------------------------------------------------

Note:
When creating the application i have used Django's Native database SQLite3 as i didnt had MongoDB for this test. 


