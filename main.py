from fastapi import FastAPI, Response
from fastapi.responses import JSONResponse
from typing import Optional
from pydantic import BaseModel
from fastapi.exceptions import RequestValidationError

app = FastAPI()


@app.get("/", summary="Describe the API")
def root():
    return {"name": "Task API", "version": "1.0", "endpoints": ["/tasks"]}

@app.get("/health", summary="Check the server is alive")
def health():
    return {"status": "ok"}

tasks = [
    {"id": 1, "title": "Learn HTTP", "done": True},
    {"id": 2, "title": "Build CRUD API", "done": False},
    {"id": 3, "title": "Push to GitHub", "done": False},
]

def find_task(task_id: int):
    for t in tasks:
        if t["id"] == task_id:
            return t
    return None

def not_found(task_id: int):
    return JSONResponse(status_code=404, content={"error": f"Task {task_id} not found"})

@app.get("/tasks", summary="List all tasks")
def list_tasks():
    return tasks

@app.get("/tasks/{task_id}", summary="Get one task")
def get_task(task_id: int):
    task = find_task(task_id)
    return task if task else not_found(task_id)
class TaskCreate(BaseModel):
    title: Optional[str] = None

@app.exception_handler(RequestValidationError)
async def bad_body(request, exc):
    return JSONResponse(status_code=400, content={"error": "Invalid request body"})

@app.post("/tasks", status_code=201, summary="Create a task")
def create_task(body: TaskCreate):
    if not body.title or not body.title.strip():
        return JSONResponse(status_code=400, content={"error": "title is required and cannot be empty"})
    new_id = max((t["id"] for t in tasks), default=0) + 1
    task = {"id": new_id, "title": body.title.strip(), "done": False}
    tasks.append(task)
    return task

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    done: Optional[bool] = None

@app.put("/tasks/{task_id}", summary="Update a task's title and/or done")
def update_task(task_id: int, body: TaskUpdate):
    task = find_task(task_id)
    if not task:
        return not_found(task_id)
    if body.title is None and body.done is None:
        return JSONResponse(status_code=400, content={"error": "Provide title and/or done"})
    if body.title is not None:
        if not body.title.strip():
            return JSONResponse(status_code=400, content={"error": "title cannot be empty"})
        task["title"] = body.title.strip()
    if body.done is not None:
        task["done"] = body.done
    return task

@app.delete("/tasks/{task_id}", status_code=204, summary="Delete a task")
def delete_task(task_id: int):
    task = find_task(task_id)
    if not task:
        return not_found(task_id)
    tasks.remove(task)
    return Response(status_code=204)
