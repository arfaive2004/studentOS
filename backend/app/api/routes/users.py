from fastapi import APIRouter, Depends

from app.api.dependencies.users import get_user_service
from app.schemas.base import SuccessResponse
from app.services.user_service import UserService
from app.schemas.user import UserCreate

router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


@router.get("/", response_model=SuccessResponse)
async def list_users(
    service: UserService = Depends(get_user_service),
):
    users = service.list_users()

    return SuccessResponse(
        message="Users fetched successfully",
        data=users,
    )
@router.post("/", response_model=SuccessResponse)
async def create_user(
    user: UserCreate,
    service: UserService = Depends(get_user_service),
):
    created_user = service.create_user(user)

    return SuccessResponse(
        message="User created successfully",
        data=created_user,
    )