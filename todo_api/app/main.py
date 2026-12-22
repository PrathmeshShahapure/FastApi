
from fastapi import FastAPI,Depends

from  .database import engine
from models.base import Base
from models import user, todo
from routers import auth
from routers import todos
from dependencies.auth import get_current_user
from models.user import User


Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth.router)
app.include_router(todos.router)

@app.get("/")
def home():
    return {"message":"Todo api is running "}


@app.get("/test-auth")
def test_auth(current_user: User = Depends(get_current_user)):
    return {
        "message": "Authentication successful",
        "username": current_user.username
    }