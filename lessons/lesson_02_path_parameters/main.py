from fastapi import FastAPI

app=FastAPI()

@app.get('/users/{user_id}')
def get_user_by_id(user_id:int):
    return {"UserID":user_id,"message":"User fetched successfully"}
