import sqlite3
from fastapi import APIRouter
from fastapi.responses import JSONResponse

from .schemas import CreateTaskSchema
from typing import List, Dict, Any

import uuid
from pathlib import Path

file = Path("./tasks.db")

router = APIRouter(prefix="/tasks", tags=["Tasks"])

tasks: List[Dict[str, Any]] = []

conn = sqlite3.connect("tasks.db")

cursor = conn.cursor()

# 3. Create a table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id TEXT PRIMARY KEY,
        title TEXT NOT NULL,
        description TEXT NOT NULL,
        due_date TEXT NOT NULL,
        completed BOOLEAN NOT NULL DEFAULT 0
    )
""")

@router.get("/")
def get_tasks():
    return tasks

@router.get("/{task_id}")
def get_task_by_id(task_id: str):

    for task in tasks:
        if task["id"] == task_id:
            return task


    return JSONResponse(
        status_code=404,
        content={
            "error":"Task not found"
        }
    )

@router.post("/")
def add_new_task(payload: CreateTaskSchema):
    new_task = payload.model_dump()
    new_task["id"] = str(uuid.uuid4())
    tasks.append(new_task)

    return {
        "message": "Task created successfully",
        "task": new_task
    }

@router.patch("/{task_id}")
def update_task(task_id: str, payload: CreateTaskSchema):
    for task in tasks:
        if task["id"] == task_id:
            update_data = payload.model_dump(exclude_unset=True)
            task.update(update_data)

            return {
                "message": "Task updated successfully",
                "task": task
            }

    # throw error when task not found
    return JSONResponse(
            status_code=404,
            content={
                "error":"Task not found"
            })

@router.delete("/{task_id}")
def delete_task(task_id: str):
    global tasks

    task_to_delete = None
    for task in tasks:
        if task["id"] == task_id:
            task_to_delete = task
            break

    if not task_to_delete:
        return JSONResponse(
            status_code=404,
            content={
                "error":"Task not found"
            })

    # Remove the task from the list
    tasks = [task for task in tasks if task["id"] != task_id]

    return JSONResponse(
        status_code=204,
        content={
        "message": "Task deleted successfully",
        "task": task_to_delete
    }
    ) 