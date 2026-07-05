from app.exceptions.base import StudentOSException


class ValidationException(StudentOSException):
    def __init__(self, message):
        super().__init__(
            message=message,
            code="VALIDATION_ERROR",
            status_code=400,
        )