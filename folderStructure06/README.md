What folder structure we make in production and real time projects

Task management app

1. Create .env file
2. Create virtual environment
3. Install libraries like fastapi, 

As we are going to create the task management app we need:
1. Users Account
2. Tasks
3. utilities

All these will come under src folder.

one main.py file

The folder structure will look like:

env
src
 tasks
  __init__.py
  controllers.py
  dtos.py
  models.py
  router.py
 user
  __init__.py
  controllers.py
  dtos.py
  models.py
  router.py
 utils
  __init__.py
  constants.py
  db.py
  helpers.py
.env
.gitignore
main.py
requirements.txt
