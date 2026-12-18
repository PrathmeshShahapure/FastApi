from fastapi import FastAPI
from pydantic import BaseModel,Field

class ProductType(BaseModel):
    id:int 
    name:str = Field(min_length=3)
    price:float=Field(gt=0)
    cost_price:float=Field(gt=0)

class ProductResponse(BaseModel):
    id:int 
    name:str 
    price:float
    
app=FastAPI()

@app.get("/products/{product_id}", response_model=ProductResponse)
def get_product(product_id: int):
    return {
        "id": product_id,
        "name": "Keyboard",
        "price": 1499.0,
        "cost_price": 900.0
    }