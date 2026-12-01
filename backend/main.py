
from contextlib import asynccontextmanager
from datetime import datetime

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel #used by FastAPI to check JSON

#from db.py
from db import get_conn, init_db

# STARTUP 
@asynccontextmanager
async def lifespan(app: FastAPI):
    # anything that needs to run at startup
    init_db()
    yield
    # anything that needs to run at shutdown

# CREATES application
app = FastAPI(title="Task manager API", lifespan=lifespan)

#CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

#DATA MODELS
class TaskCreate(BaseModel):
    title: str #required
    description: str = "" #optional, default blank

class TaskUpdate(BaseModel): #all fields required
    title: str
    description: str
    completed: bool

# using: field | None = None
# meaning can be a field value or nothing & otherwise defeaults to nothing
class TaskPatch(BaseModel):
    title: str | None = None
    description: str | None = None
    completed: bool | None = None

class Task(BaseModel):
    id: int 
    title: str
    description: str
    completed: bool
    created_at: datetime



#if request is missing a required field/incorrect type for field 
#FastAPI with respond with 422 unprocessable entity error 

#every task
@app. get("/tasks", response_model=list[Task])
def list_tasks():
    #opens, uses & closes the connection 
    with get_conn() as conn:
        # select all, fetch all provides list of dicts
        return conn.execute("SELECT * FROM tasks ORDER BY created_at"). fetchall()

#get one task
@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    with get_conn() as conn:
        #Prevent SQL injection, use %s as placeholder
        #fetchone() returns the row as a dict / none if not found
        task = conn.execute("SELECT * FROM tasks WHERE id = %s", (task_id,)).fetchone()
    #if there isnt anything there
    if task is None: 
        raise HTTPException(status_code=404 ,detail="Task not found")
    return task

#create a task
#responds with 201 for successful creation, not deafult 200 OK
@app.post("/tasks", response_model=Task, status_code=201)
#this reads request body, checks and provides the object
def create_task(body: TaskCreate):
    with get_conn() as conn:
        return conn.execute(
            #postgres creates id, completed, created_at fields itself (using the defaults from schema)
            #returns the whole new row, including id
            "INSERT INTO tasks (title, description) VALUES (%s, %s) RETURNING *",
            (body.title, body.description), 
        ).fetchone()

#update a task
#put updates/replaces all fields
@app.put("/tasks/{task_id}", response_model=Task)
#takes in task_id (from URL) & body (from JSON)
def update_task(task_id: int, body: TaskUpdate):
    with get_conn() as conn:
        task = conn.execute(
            #finds the row of the ID & changes values
            #returns the updated row
            "UPDATE tasks SET title = %s, description = %s, completed = %s WHERE id = %s RETURNING *",
            (body.title, body.description, body.completed, task_id),
                ).fetchone()
    # same as get, if none = not found
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

#extra - added patch so we can update a single field
#update one task's field
#limitation = cannot update a field to empty or null
@app.patch("/tasks/{task_id}", response_model=Task)
def patch_task(task_id: int, body: TaskPatch):
    with get_conn() as conn:
        task = conn.execute(
            #using """ to spread SQL over multiple line
            #COALESCE(value, field) = returns the first value that isn't null
            #if %s has a value, it will be used, otherwise uses current value (no change)
            """ UPDATE tasks SET 
                title = COALESCE(%s, title),
                description = COALESCE(%s, description),
                completed = COALESCE(%s, completed)
                WHERE id = %s RETURNING * """, 
                (body.title, body.description, body.completed, task_id),
                ).fetchone()
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

#delete a task
#responds with 204 = No content as no return
@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    with get_conn() as conn:
        deleted = conn.execute(
            #finds row of the ID & removes it
            #only returns ID to confirm deleted
            "DELETE FROM tasks WHERE id = %s RETURNING id", (task_id,)
        ).fetchone()
    if deleted is None:
        raise HTTPException(status_code=404, detail="Task not found")
    

