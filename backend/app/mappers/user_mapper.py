from app.models.user import User
from app.schemas.user import UserResponse


def to_user_response(user: User) -> UserResponse:
    return UserResponse.model_validate(user)