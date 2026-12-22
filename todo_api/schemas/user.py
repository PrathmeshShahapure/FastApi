from pydantic import BaseModel,EmailStr,Field

# registration req
class UserCreate(BaseModel):
    username:str 
    email:EmailStr
    password: str = Field(min_length=4)

# login req
class UserLogin(BaseModel):
    email: EmailStr
    password: str = Field(min_length=4)
