from fastapi import FastAPI,APIRouter
import os

base_router = APIRouter(
    prefix="/api/v1",
    tags=["api-v1"]
)

@base_router.get("/")
async def wecome():
    app_name = os.getenv("APP-NAME")
    app_version = os.getenv("APP-VERSION")
    return {
        "app_name": app_name,
        "app_version": app_version    
         }