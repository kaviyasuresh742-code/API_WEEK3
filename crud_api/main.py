
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# 1. In-memory dictionary
todos = {}

# 2. Generate unique IDs
next_id = 1


# 3. Model for creating a Todo
class TodoCreate(BaseModel):
    title: str
    description: str
    completed: bool = False


# 4. Model for completely updating a Todo
class TodoUpdate(BaseModel):
    title: str
    description: str
    completed: bool


# 5. Model for partially updating a Todo
class TodoPatch(BaseModel):
    title: str | None = None
    description: str | None = None
    completed: bool | None = None


# 6. CREATE - POST
@app.post("/todos", status_code=201)
def create_todo(todo: TodoCreate):

    global next_id

    new_todo = {
        "id": next_id,
        "title": todo.title,
        "description": todo.description,
        "completed": todo.completed
    }

    todos[next_id] = new_todo

    next_id += 1

    return new_todo


# 7. READ ALL - GET
@app.get("/todos")
def get_all_todos():

    return list(todos.values())


# 8. READ ONE - GET
@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):

    if todo_id not in todos:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    return todos[todo_id]


# 9. UPDATE - PUT
@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, todo: TodoUpdate):

    if todo_id not in todos:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    updated_todo = {
        "id": todo_id,
        "title": todo.title,
        "description": todo.description,
        "completed": todo.completed
    }

    todos[todo_id] = updated_todo

    return updated_todo


# 10. PARTIAL UPDATE - PATCH
@app.patch("/todos/{todo_id}")
def patch_todo(todo_id: int, todo: TodoPatch):

    if todo_id not in todos:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    update_data = todo.model_dump(exclude_unset=True)

    todos[todo_id].update(update_data)

    return todos[todo_id]


# 11. DELETE - DELETE
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):

    if todo_id not in todos:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    deleted_todo = todos.pop(todo_id)

    return {
        "message": "Todo deleted successfully",
        "deleted_todo": deleted_todo
    }
