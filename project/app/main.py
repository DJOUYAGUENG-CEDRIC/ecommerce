from fastapi import FastAPI
from app.config import settings

app = FastAPI(title=settings.APP_NAME)

@app.get("/ping")
def ping():
    return {"message": "pong", "app": settings.APP_NAME}
