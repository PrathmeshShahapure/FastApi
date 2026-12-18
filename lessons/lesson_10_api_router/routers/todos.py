from fastapi import APIRouter

router=APIRouter()

@router.get('/todos')
def send_todos():
    return  [
        {"id": 1, "title": "Learn FastAPI"},
        {"id": 2, "title": "Build Todo API"}
    ]