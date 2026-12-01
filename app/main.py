from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import init_db
from app.routers import tasks


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(title="Task Management API", lifespan=lifespan)
app.include_router(tasks.router)


@app.get("/")
def health_check():
    return {"message": "Task Management API is running"}
