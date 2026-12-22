from pydantic import BaseModel,Field


class TodoCreate(BaseModel):
    title:str=Field(min_length=3,max_length=100)
    description:str | None = None


class TodoResponse(BaseModel):
    id:int
    title:str
    description:str | None 
    completed:bool
    user_id:int

model_config = {"from_attributes": True}