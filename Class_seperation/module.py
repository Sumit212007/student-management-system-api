from pydantic import BaseModel,Field

class Student(BaseModel):
    id:int
    name:str
    age:int

class StudentCreate(BaseModel):
    name:str=Field(min_length=2)
    age:int=Field(gt=0)

class StudentUpdate(BaseModel):
    name:str=Field(min_length=2)
    age:int=Field(gt=0)