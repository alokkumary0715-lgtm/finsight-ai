from fastapi import FastAPI

app = FastAPI(
    title="FinSight AI",
    description="Multi-Agent Financial Research Platform",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to FinSight AI"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "FinSight AI"
    }