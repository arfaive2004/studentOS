from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate
from app.mappers.user_mapper import to_user_response
from app.core.security import hash_password
class UserService:

    def __init__(self, repository: UserRepository):
        self.repository = repository

    def list_users(self):
        users = self.repository.get_all_users()
        return [
            to_user_response(user)
            for user in users
        ]

    def create_user(self, user_data: UserCreate):

        user = User(
            full_name=user_data.full_name,
            email=user_data.email,
            password_hash=hash_password(user_data.password),   # temporary
        )

        created_user = self.repository.create_user(user)
        return to_user_response(created_user)