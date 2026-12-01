from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from models.format_model import Format
from schemas.format_schema import FormatCreate, FormatUpdate


def get_formats(db: Session, skip: int = 0, limit: int = 100) -> list[Format]:
    return list(db.scalars(select(Format).order_by(Format.id).offset(skip).limit(limit)))


def get_format(db: Session, format_id: int) -> Format:
    format = db.get(Format, format_id)

    if format is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Format with id {format_id} not found",
        )

    return format


def create_format(db: Session, format_data: FormatCreate) -> Format:
    existing_format = db.scalar(
        select(Format).where(Format.name == format_data.name)
    )

    if existing_format is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Format '{format_data.name}' already exists",
        )

    format = Format(name=format_data.name)
    db.add(format)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Format '{format_data.name}' already exists",
        )

    db.refresh(format)
    return format


def update_format(db: Session, format_id: int, format_data: FormatUpdate) -> Format:
    format = get_format(db, format_id)

    existing_format = db.scalar(
        select(Format).where(
            Format.name == format_data.name,
            Format.id != format_id,
        )
    )

    if existing_format is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Format '{format_data.name}' already exists",
        )

    format.name = format_data.name

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Format '{format_data.name}' already exists",
        )

    db.refresh(format)
    return format


def delete_format(db: Session, format_id: int) -> Format:
    format = get_format(db, format_id)
    db.delete(format)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Format with id {format_id} is in use by an album edition",
        )

    return format
