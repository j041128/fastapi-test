from fastapi import APIRouter

from app.api.routes import root, products

api_router = APIRouter()
api_router.include_router(root.router)
api_router.include_router(products.router)