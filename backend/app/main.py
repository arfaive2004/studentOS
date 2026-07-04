from fastapi import FastAPI

app = FastAPI(
    title="StudentOS Backend",
    version="0.1.0",
)


@app.get("/")
def root():
    return {
        "message": "Welcome to StudentOS Backend"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "StudentOS Backend",
        "version": "0.1.0",
    }