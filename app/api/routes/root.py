from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def root():
    return {"message": "Hello World"}
@router.get("/healthz")
def health():
    return {"Health Check": "OK"}