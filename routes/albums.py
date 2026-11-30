from fastapi import APIRouter

router = APIRouter(
    prefix="/albums",
    tags=["Albums"]
)