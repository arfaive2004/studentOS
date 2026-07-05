from app.exceptions.base import StudentOSException


class NotFoundException(StudentOSException):
    def __init__(self, resource="Resource"):
        super().__init__(
            message=f"{resource} not found",
            code="NOT_FOUND",
            status_code=404,
        )