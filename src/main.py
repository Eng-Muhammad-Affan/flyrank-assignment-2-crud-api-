from fastapi import FastAPI
from src.crud import router as task_router

app = FastAPI()

app.include_router(task_router)

@app.get("/")
def info():
    return {
        "name":"Task API",
        "version":"1.0",
        "endpoints":["/tasks"]
    }

@app.get("/health")
def health_checks():
    return {
        "status":"ok"
    }