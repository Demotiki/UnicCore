from fastapi import FastAPI
from sqlalchemy import text

from backend.database.connection import engine

app = FastAPI(title="UnicCore")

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