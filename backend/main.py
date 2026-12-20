from fastapi import FastAPI
from sqlalchemy import text

from backend.database.connection import engine
from backend.routers.auth import router as auth_router

app = FastAPI(title="UnicCore")

app.include_router(auth_router)

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/health/db")
def database_health_check():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))

        return {
            "database": "connected",
            "result": result.scalar_one()
        }