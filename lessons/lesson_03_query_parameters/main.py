from fastapi import FastAPI
app=FastAPI()

@app.get('/products')
def get_products(category:str=None,limit:int=10):
    return {"category":category,"limit":limit}