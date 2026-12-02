from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from database.database import get_db
from schemas.format_schema import (
    FormatCreate,
    FormatUpdate,
    FormatResponse
)
from controllers import format_controller


router = APIRouter(prefix="/formats", tags=["Formats"])


@router.get("", response_model=list[FormatResponse])
def get_formats(db: Session = Depends(get_db)):
    return format_controller.get_formats(db)


@router.get("/{format_id}", response_model=FormatResponse)
def get_format(
    format_id: int,
    db: Session = Depends(get_db)
):
    return format_controller.get_format(db, format_id)


@router.post(
    "",
    response_model=FormatResponse,
    status_code=status.HTTP_201_CREATED
)
def create_format(
    format_data: FormatCreate,
    db: Session = Depends(get_db)
):
    return format_controller.create_format(db, format_data)


@router.put("/{format_id}", response_model=FormatResponse)
def update_format(
    format_id: int,
    format_data: FormatUpdate,
    db: Session = Depends(get_db)
):
    return format_controller.update_format(db, format_id, format_data)


@router.delete("/{format_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_format(
    format_id: int,
    db: Session = Depends(get_db)
) -> None:
    format_controller.delete_format(db, format_id)
