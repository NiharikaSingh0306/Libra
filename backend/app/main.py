
from fastapi import FastAPI
app = FastAPI(
    title="Libra API",
    description="AI-powered legal notice explainer",
    version="0.1.0",
)

@app.get("/")
def root():
    return {
        "message": "Welcome to Libra API",
        "status": "running",
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
    }
