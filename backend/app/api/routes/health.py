from fastapi import APIRouter, Depends

from app.api.dependencies.health import get_api_version
from app.core.config import settings
from app.schemas.base import SuccessResponse

router = APIRouter(tags=["Health"])


@router.get("/health", response_model=SuccessResponse)
async def health(
    version: str = Depends(get_api_version),
):
    return SuccessResponse(
        message="Health check successful",
        data={
            "status": "healthy",
            "service": settings.APP_NAME,
            "version": version,
        },
    )