# from fastapi import FastAPI
# from app.api.router import api_router
# from app.core.config import settings
# from fastapi.middleware.cors import CORSMiddleware
# from app.core.logging import logger
# from contextlib import asynccontextmanager

# logger.info("StudentOS Backend Started")
# app = FastAPI(
#     title="StudentOS Backend",
#     version="0.1.0",
#     description="Backend API for StudentOS",
# )

# app = FastAPI(
#     title=settings.APP_NAME,
#     version=settings.APP_VERSION,
#     description="Backend API for StudentOS",
# )

# app.include_router(api_router, prefix=settings.API_PREFIX)

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://localhost:3000"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# @asynccontextmanager
# async def lifespan(app: FastAPI):
#     logger.info("Starting StudentOS Backend")
#     yield
#     logger.info("Stopping StudentOS Backend")


# app = FastAPI(
#     lifespan=lifespan,
#     title=settings.APP_NAME,
#     version=settings.APP_VERSION,
# )

# @app.get("/")
# async def root():
#     return {
#         "message": "Welcome to StudentOS Backend"
#     }
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.exception_handler import register_exception_handlers
from app.api.router import api_router
from app.core.config import settings
from app.core.logging import logger
from sqlalchemy import text
from app.db.database import engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting StudentOS Backend")
    yield
    logger.info("Stopping StudentOS Backend")


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Backend API for StudentOS",
    lifespan=lifespan,
)

register_exception_handlers(app)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix=settings.API_PREFIX)


@app.get("/")
async def root():
    return {
        "message": "Welcome to StudentOS Backend"
    }

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting StudentOS Backend")

    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        logger.info(f"Database Connected: {result.scalar()}")

    yield

    logger.info("Stopping StudentOS Backend")