from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.exceptions.base import StudentOSException
from app.schemas.base import ErrorDetails, ErrorResponse


def register_exception_handlers(app: FastAPI):

    @app.exception_handler(StudentOSException)
    async def studentos_exception_handler(
        request: Request,
        exc: StudentOSException,
    ):
        return JSONResponse(
            status_code=exc.status_code,
            content=ErrorResponse(
                message=exc.message,
                error=ErrorDetails(
                    code=exc.code,
                    details=exc.details,
                ),
            ).model_dump(),
        )