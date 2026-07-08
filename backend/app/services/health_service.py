from app.core.config import settings


class HealthService:

    def get_health(self):
        return {
            "status": "healthy",
            "service": settings.APP_NAME,
            "version": settings.APP_VERSION,
        }