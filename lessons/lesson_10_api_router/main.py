
from fastapi import FastAPI,Depends
from lessons.lesson_10_api_router.routers import users,todos

app=FastAPI()

app.include_router(users.router)
app.include_router(todos.router)
