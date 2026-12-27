
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.config import settings

# Import database models so SQLAlchemy registers their tables.
from app.models.record import Record
from app.models.ai_conversation import AIConversation

# Import API routers.
from app.routers.records import router as records_router
from app.routers.ai import router as ai_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield


app = FastAPI(
    title=settings.APP_NAME,
    description="A local AI-powered CRUD API built with FastAPI and Ollama.",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/", tags=["Health"])
def root():
    return {
        "message": "Local AI CRUD API is running!",
        "status": "healthy",
    }


@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "healthy"}


# Register API routers.
app.include_router(records_router)
app.include_router(ai_router)
