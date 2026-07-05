from app.exceptions.base import StudentOSException


class AuthenticationException(StudentOSException):
    def __init__(self, message="Invalid credentials"):
        super().__init__(
            message=message,
            code="AUTHENTICATION_ERROR",
            status_code=401,
        )