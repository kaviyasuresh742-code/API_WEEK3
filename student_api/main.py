
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# Create FastAPI application
app = FastAPI()


# Pydantic model for incoming student data
class StudentCreate(BaseModel):
    name: str
    age: int
    course: str


# Pydantic model for student response
class StudentResponse(BaseModel):
    id: int
    name: str
    age: int
    course: str


# Temporary student storage
students = []

next_id = 1


# POST endpoint - Create student
@app.post(
    "/students",
    response_model=StudentResponse,
    status_code=201
)
def create_student(student: StudentCreate):

    global next_id

    new_student = {
        "id": next_id,
        "name": student.name,
        "age": student.age,
        "course": student.course
    }

    students.append(new_student)

    next_id += 1

    return new_student


# GET endpoint - Retrieve student by ID
@app.get(
    "/students/{id}",
    response_model=StudentResponse
)
def get_student(id: int):

    for student in students:

        if student["id"] == id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
