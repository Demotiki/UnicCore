from fastapi import FastAPI

app = FastAPI(title="UnicCore")

@app.get("/health")
def health_check():
    return {"status": "ok"}