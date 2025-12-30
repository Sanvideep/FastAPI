from typing import List, Optional
from enum import IntEnum
from fastapi import FastAPI

api=FastAPI()

# GET, POST, PUT, DELETE, PATCH, OPTIONS, HEAD, TRACE

all_todos=[
    {"id":1,"todo_name":"Do laundry"},
    {"id":2,"todo_name":"Buy groceries"},
    {"id":3,"todo_name":"Clean the house"}  
]

@api.get("/")
def index():
    return {"message": "Hello, World!"}

#Path Parameter
@api.get("/todos/{id}")
async def get_todo(id: int):
    for todo in all_todos:
        if todo["id"]==id:
            return todo
    return {"message":"Todo not found"}

@api.get("/todos/")
def get_todo(first_n: int = None):
    if first_n:
        return all_todos[:first_n]
    else:
        return all_todos

@api.post("/todos")
def create_todo(todo:dict):
    new_id=max(todo["id"] for todo in all_todos)+1

    new_todo={
        "id":new_id,
        "todo_name":todo["todo_name"]
    }
    all_todos.append(new_todo)
    return new_todo

@api.put("/todos/{id}")
def update_todo(id:int, updated_todo:dict):
    for todo in all_todos:
        if todo["id"]==id:
            todo["todo_name"]=updated_todo["todo_name"]
            return todo
    return {"message":"Todo not found"}

@api.delete("/todos/{id}")
def delete_todo(id:int):
    for todo in all_todos:
        if todo["id"]==id:
            all_todos.remove(todo)
            return {"message":"Todo deleted successfully"}
    return {"message":"Todo not found"}