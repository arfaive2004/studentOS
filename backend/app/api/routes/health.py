from fastapi import APIRouter, Depends

from app.schemas.base import SuccessResponse
from app.services.health_service import HealthService
from app.api.dependencies.services import get_health_service

router = APIRouter(tags=["Health"])


@router.get("/health", response_model=SuccessResponse)
async def health(
    service: HealthService = Depends(get_health_service),
):
    return SuccessResponse(
        message="Health check successful",
        data=service.get_health(),
    )