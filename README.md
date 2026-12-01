# Task Manager Application
This is a very simple full-stack task manager. Allows users to create, view, edit, complete & delete tasks.

# Tech Stack
- Frontend: Next.js, HTML, CSS (working on now)
- Backend: Python, FastAPI (RestAPI & JSON)
- Database: PostgreSQL

# How it works

Browser (Next.js) > [HTTP & JSON] > FastAPI > [SQL] > Postgres

Postgres > [JSON] > FastAPI > [HTTP & JSON] > Browser

Frontend can send HTTP requests to the API, FastAPI then validates the JSON, runs the SQL query to Postgres & returns the result back as JSON. 

#API Endpoints

GET /tasks = lists all tasks
GET /tasks/{task_id} = gets one task
POST /tasks = creates a task
PUT /tasks/{task_id} = updates a task (all fields)
PATCH /tasks/{task_id} = updates a task (for the fields given only)
DELETE /tasks/{task_id} = deletes a task

INTERACTIVE API DOCS (provided by FastAPI):  http://127.0.0.1:8000/docs 

# Prerequisites
- Python 3.12+
- PostgreSQL 
- Node.js

#Create database in postgres

#Run the backend
1. python3 -m venv .venv 
2. source .venv/bin/activate
3. pip install -r requirements.txt
4. cp .env.example .env
5. fastapi dev main.py
(tasks table is created automatically on server startup) 

#Run the frontend (in progress)

Project Structure

backend/
|-- main.py
|-- db.py
|-- schema.sql
|-- requirements.txt
|-- .env.example

Design Notes
- all SQL queries use %s placeholders (to avoid direct insertion = injection protection)
- Dataabase defeault: id, completed & created_at are filled in by Postgres on task creation
- PUT & PATCH: PUT can only replace all values in task, where PATCH can update 0 to all values (by using COALESCE to make optional)
- Still on local host version - API only allows requests from localhost:3000


