from fastapi import FastAPI

app = FastAPI(
    title="SpecShield AI",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to SpecShield AI"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }