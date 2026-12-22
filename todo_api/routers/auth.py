
import os
from dotenv import load_dotenv
from datetime import datetime,timedelta,timezone
from jose import jwt
from fastapi import APIRouter,Depends,status,HTTPException
from app.database import get_db
from sqlalchemy.orm import Session
from schemas.user import UserCreate,UserLogin
from models.user import User
from passlib.context import CryptContext

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))

router=APIRouter(prefix="/auth",tags=["Authentication"])

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

# Hash the password
def hash_password(password: str):
    return pwd_context.hash(password)


# Verify the password
def verify_password(plain_password: str, hashed_password: str):
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(data: dict):

    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})

    return jwt.encode(to_encode, SECRET_KEY,algorithm=ALGORITHM)


@router.post("/register",status_code=status.HTTP_201_CREATED)
def register(user_data:UserCreate,db:Session=Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
       raise HTTPException(status_code=400,detail="User alredy Exist !!!")

    new_user = User(
    username=user_data.username,
    email=user_data.email,
    hashed_password=hash_password(user_data.password)
)

    db.add(new_user)

    db.commit()
    db.refresh(new_user)
    return {"messge":"User Register Successfully"}


@router.post("/login",status_code=status.HTTP_200_OK)
def login(login_data:UserLogin,db:Session=Depends(get_db)):
    existing_user = db.query(User).filter(User.email == login_data.email).first()

    if not existing_user:
           raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid email or password")

    check_pass = verify_password(login_data.password,existing_user.hashed_password)

    if not check_pass:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid email or password")

    access_token = create_access_token(data={"sub": str(existing_user.id)})

    return {
    "access_token": access_token,
    "token_type": "bearer"
    }

    
