from fastapi import FastAPI,HTTPException
from pydantic import BaseModel, Field

app = FastAPI() # this will going to show our entire application

class Student(BaseModel):
    id:int
    name:str
    age:int

class StudentCreate(BaseModel):
    id:int
    name:str = Field(min_length=2)
    age:int = Field(gt=0)

class StudentUpdate(BaseModel):
    name:str = Field(min_length=2)
    age:int = Field(gt=0)

students = []

@app.post("/create", status_code=201)
def create_student(student:StudentCreate):
    students.append(student)
    return {
        "id": student.id,
        "name": student.name,
        "age": student.age
    }

@app.get("/students")
def get_all_student():
    return students

@app.get("/student/{student_id}")
def get_student(student_id:int):
    for student in students:
        if student.id == student_id:
            return student
    raise HTTPException(
        status_code=404,
        detail="Student not found!."
    )

@app.put("/students/{student_id}")
def update_student(student_id:int ,data:StudentUpdate):
    # enumerate - lets you loop through a list and get both the position (index) and the value at the same time.
    for index,student in enumerate(students): 
        if student.id == student_id:
            update = Student(id=student_id,name=data.name,age=data.age)
            students[index] = update
            return update
        
    raise HTTPException(
        status_code=404,
        detail="student not found!"
    )

@app.delete("/students/{student_id}")
def delete_student(student_id:int):
    for index,student in enumerate(students):
        if student.id == student_id:
            students.pop(index)
            return {
                "detail":"student has been removed!."
            }
    raise HTTPException(
        status_code=404,
        detail="student not found!"
    )