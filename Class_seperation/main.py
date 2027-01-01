from fastapi import FastAPI ,HTTPException
from module import Student, StudentCreate, StudentUpdate
from database import connection, cursor

app = FastAPI()

@app.post("/create",response_model=Student,status_code=201)
def create_student(student:StudentCreate):
    cursor.execute("""
    INSERT INTO students(name,age)
    VALUES(?,?)
    """,(student.name,student.age))

    connection.commit()

    student_id = cursor.lastrowid

    return {
        "id": student_id,
        "name":student.name,
        "age":student.age
    }

@app.get("/students",response_model=list[Student])
def get_all_student():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    result = []

    for student in students:
        student_data = {
            "id":student[0],
            "name":student[1],
            "age":student[2]
        }

        result.append(student_data)

    return result

@app.get("/student/{student_id}",response_model=Student)
def get_student(student_id:int):
    cursor.execute("""
    SELECT * FROM students WHERE id = ?
    """,(student_id,))
    student = cursor.fetchone()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="student not found."
        )

    return {
        "id":student[0],
        "name":student[1],
        "age":student[2]
    }

@app.put("/student/{student_id}")
def update_student(student_id:int,student:StudentUpdate):
    cursor.execute("""
    UPDATE students 
    SET name = ? ,age = ?
    WHERE id = ?
    """,(student.name,student.age,student_id))

    if cursor.rowcount == None:
        raise HTTPException(
            status_code=404,
            detail="student not found."
        )

    connection.commit()

    return {
        "message":"student data update successfully."
    }

@app.delete("/student/{student_id}")
def delete_student(student_id:int):
    cursor.execute("DELETE FROM students WHERE id = ?",(student_id,))

    if student_id is None:
        raise HTTPException(
            status_code=404,
            detail="student not found."
        )

    connection.commit()

    return {
        "message":"student has been deleted successfully."
    }
