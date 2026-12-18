from fastapi import FastAPI
from pydantic import BaseModel

class UserType(BaseModel):
    name:str
    email:str
    age:int 

app=FastAPI()

@app.post('/users')
def create_user(user:UserType):
    return {
    "message": "User created successfully",
    "user": {
        "name": user.name,
        "email": user.email,
        "age": user.age
    }
}