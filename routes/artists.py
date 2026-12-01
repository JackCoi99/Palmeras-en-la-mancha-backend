from fastapi import APIRouter

router = APIRouter(
    prefix="/artists",
    tags=["Artists"]
)