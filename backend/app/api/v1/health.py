from fastapi import APIRouter

from backend.app.core.config import settings


router = APIRouter(
    prefix="/health",
    tags=["Health"]
)


@router.get("/live")
async def liveness():

    return {
        "status": "healthy",
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION
    }


@router.get("/ready")
async def readiness():

    return {
        "status": "ready"
    }