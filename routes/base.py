from fastapi import FastAPI, APIRouter
import os
# from dotenv import load_dotenv

base_router = APIRouter(
    prefix="/api/v1",
    tags=["api_v1"],
)


@base_router.get("/health")
async def health():
    app_name = os.getenv("APP_NAME")
    app_version = os.getenv("APP_VERSION")
    return {
        "status": "ok", 
        "app_name": app_name,
        "app_version": app_version
        
            }