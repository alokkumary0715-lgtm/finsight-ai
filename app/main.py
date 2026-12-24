from fastapi import FastAPI

from app.api.financial_routes import router
from app.core.config import settings


app = FastAPI(
    title=settings.APP_NAME,
    description="Multi-Agent Financial Research Platform",
    version="0.2.0"
)


app.include_router(router)


@app.get("/")
def home():

    return {
        "message": "Welcome to FinSight AI"
    }


@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "service": settings.APP_NAME
    }