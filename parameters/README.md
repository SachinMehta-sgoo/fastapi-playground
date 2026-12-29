Path Parameters:

http://127.0.0.1/product/1 . This is an example of path parameter.

http://127.0.0.1/product?id=1&name=phone

Path Parameters: When we know how many of the parameters to be passed. Parameters are fixed and compulsory

Query Parameters: When we have to pass lots of parameters even we dont know
In the query parameters, fastapi also gives us all the data in request.

I can pass the data from the fronted to the backend using the api I can use path or query param




1. Path Parameters
Purpose: Identify a specific resource.

Use path parameters when the value is essential to identify which resource the API should work with.

Example: Suppose you have an employee management application and want to retrieve information about a particular employee.
from fastapi import FastAPI

app = FastAPI()

@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):

    return {
        "employee_id": employee_id,
        "message": "Employee details fetched successfully"
    }


API request:
GET /employees/101




2. Query Parameters
Purpose: Filter, sort, search, paginate, or customize the results.

Suppose you want to fetch employees based on department and location.
@app.get("/employees")
def get_employees(department: str, location: str = "India"):

    return {
        "department": department,
        "location": location
    }


API request:
GET /employees?department=IT&location=USA