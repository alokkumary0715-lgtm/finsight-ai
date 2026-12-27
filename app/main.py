from fastapi import FastAPI

from app.core.config import settings

from app.api.financial_routes import (
    router as financial_router
)

from app.api.mcp_routes import (
    router as mcp_router
)


app = FastAPI(
    title=settings.APP_NAME,
    description="Multi-Agent Financial Research Platform",
    version="0.3.0"
)


# Register API routers

app.include_router(financial_router)
app.include_router(mcp_router)


@app.get("/")
def home():

    return {
        "message": "Welcome to FinSight AI",
        "version": app.version
    }


@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "service": settings.APP_NAME
    }