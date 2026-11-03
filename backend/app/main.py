import logging
import os
import sys
from contextlib import asynccontextmanager

# Ensure both backend root and app directory are in sys.path
# This allows running either `uvicorn main:app` from within app/
# or `uvicorn app.main:app` from backend/
_current_dir = os.path.dirname(os.path.abspath(__file__))
_parent_dir = os.path.dirname(_current_dir)
for _path in [_parent_dir, _current_dir]:
    if _path not in sys.path:
        sys.path.insert(0, _path)

try:
    from app.config import settings
    from app.database import init_database
    from app.routers.auth import router as auth_router
    from app.routers.upload import router as upload_router
    from app.routers.ai import router as ai_router
    from app.routers.history import router as history_router
except ImportError:
    from config import settings
    from database import init_database
    from routers.auth import router as auth_router
    from routers.upload import router as upload_router
    from routers.ai import router as ai_router
    from routers.history import router as history_router

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-7s | %(name)s | %(message)s",
)
logger = logging.getLogger("main")

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Initializing StudyBuddy Exam Prep AI Backend...")
    await init_database()
    yield
    logger.info("StudyBuddy Exam Prep AI Backend shutdown complete.")

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="FastAPI Backend Service for StudyBuddy Exam Prep AI with Auth & Secure File Uploads",
    lifespan=lifespan,
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register Routers from routers folder
app.include_router(auth_router)
app.include_router(upload_router)
app.include_router(ai_router)
app.include_router(history_router)

@app.get("/api/health")
async def health():
    return {
        "status": "healthy",
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION,
    }

@app.get("/")
async def root():
    return {
        "message": "Welcome to StudyBuddy Exam Prep AI API",
        "docs_url": "/docs",
        "health_url": "/api/health",
        "upload_url": "/api/upload",
    }
