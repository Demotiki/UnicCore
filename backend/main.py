from fastapi import FastAPI

app = FastAPI(title="UnocCore")

@app.get("/health")
def health_check():
    return {"status": "ok"}