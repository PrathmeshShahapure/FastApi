from fastapi import FastAPI
from pydantic import BaseModel,Field

class ProductType(BaseModel):
    name:str = Field(min_length=3)
    price:int=Field(gt=0)
    description:str|None=None
    in_stock:bool=True


app=FastAPI()

@app.post('/products')
def create_user(product:ProductType):
    return {
    "message": "User created successfully",
    "product": product
}