lecture 07, video no 8. Connect PostgreSQL Database with FastAPI using SQLAlchemy

First I have installed postgressql in my local wsl and pgadmin4 for gui
Create the DB and connect on gui
-- Create a database
CREATE DATABASE fastapi_db;

-- Create a separate application user
CREATE USER fastapi_user WITH PASSWORD 'YourStrongPassword';

-- Give the application user access to the database
GRANT ALL PRIVILEGES ON DATABASE fastapi_db TO fastapi_user;

Afte the connection is done, go to .env file and create the env:
DB_CONNECTION="postgresql://username:password@hostname:5432/database_name"

so in this part, 
created the settings.py and db.py and created the basic connection with the database




Lecture 08, video no 9. FastAPI Database Models - Create Tables with SQLAlchemy ORM

Created the first task model and simply just imported that in the main.py


Lecture 09, video 10 10 Create POST Endpoint with Database - Insert Data in FastAPI
First of all comment the line in main.py file to create the empty schema in database

Now, inside the tasks we need to create controller, router


Lecture 10, video 11 Create GET Endpoint with Database - Fetch Data in FastAPI

create the get_data functions in controller and created the route for that in router.py

Lecture 11, video 12 12 FastAPI GET Endpoint - Fetch Specific Record from Database by ID

Studied about some of the most commonly Used http status codes, 200, 4XX, 5XX
Also, created one controller one_task and its respective route in router.py

Lecture 12, video 13 FastAPI Update & Delete Records - Complete CRUD Operations

first we are going to create one controller for update in db and then its corresponding route in router.
second we are going to create one controller for delete in db and then its corresponding route in router.

Lecture 13, video 14 Production-Ready FastAPI - Improve Endpoints & Best Practices

1. Delete function should return None as a best practise.
2. Instead of sending/returning the message as a string, we should send a http status code as a best practise
3. We can also define a dtos for our route paths. For example we are sending full list, but we dont want that it should return all of them. For exaple username and password. the user send both, but password will not be send as response.
4. Always define the type of db i.e., session