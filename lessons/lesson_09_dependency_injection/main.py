# 1. What is Dependency Injection?
# Imagine you have three endpoints:
# - GET /todos
# - POST /todos
# - DELETE /todos/{todo_id}
# All three endpoints need to verify whether the user is authenticated.
# One approach is to write the authentication logic separately inside every endpoint.
# But that's repetitive.
# Instead, we can write the authentication logic once and reuse it wherever needed.
# This is called Dependency Injection (DI).
# In simple words:
# Dependency Injection means providing a function or resource that another function needs, instead of creating that dependency repeatedly inside it.

from fastapi import FastAPI,Depends

app=FastAPI()

def get_current_user():
   return {
    "id": 1,
    "name": "prath",
    "role": "admin" }

@app.get("/profile")
def get_profile_details(user=Depends(get_current_user)):
   return user 

@app.get("/dashboard")
def show_dash(user=Depends(get_current_user)):
   return {"message":"Welcome to Dashboard", "user":user }   