from fastapi import APIRouter, Depends

from app.api.dependencies.users import get_user_service
from app.schemas.base import SuccessResponse
from app.services.user_service import UserService

router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


@router.get("/", response_model=SuccessResponse)
async def list_users(
    service: UserService = Depends(get_user_service),
):
    return SuccessResponse(
        message="Users fetched successfully",
        data=service.list_users(),
    )