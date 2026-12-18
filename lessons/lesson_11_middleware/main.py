from fastapi import FastAPI, Request

app=FastAPI()

@app.middleware("http")
async def middleware_flow(request:Request,call_next) :

    print("Request received")

    response = await call_next(request)

    print("Response send")

    return response

@app.get("/profile")
def get_users():
    return {"name": "Prath", "role": "admin"}