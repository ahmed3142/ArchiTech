# /backend/app/api/v1/api.py
from fastapi import APIRouter
from app.api.v1.endpoints import project

api_router = APIRouter()
api_router.include_router(project.router, prefix="/project", tags=["Project Generation"])