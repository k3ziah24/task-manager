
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



