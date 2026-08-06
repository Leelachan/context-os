from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from api.health import router as health_router
from api.prompt import router as prompt_router

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version
)

# Allow the React frontend to access the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {
        "message": "Welcome to ContextOS!",
        "version": settings.app_version
    }


app.include_router(
    health_router,
    prefix="/health",
    tags=["Health"]
)

app.include_router(
    prompt_router,
    prefix="/prompt",
    tags=["Prompt"]
)