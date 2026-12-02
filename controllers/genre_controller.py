from sqlite3 import SQLITE_CONSTRAINT_UNIQUE

from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from models.genre_model import Genre
from schemas.genre_schema import GenreCreate


def list_genres(db: Session) -> list[Genre]:
    return db.query(Genre).order_by(Genre.type).all()


def create_genre(db: Session, data: GenreCreate) -> Genre:
    genre = Genre(type=data.name)
    db.add(genre)

    try:
        db.commit()
    except IntegrityError as error:
        db.rollback()
        if getattr(error.orig, "sqlite_errorcode", None) == SQLITE_CONSTRAINT_UNIQUE:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Genre already exists",
            ) from error
        raise

    db.refresh(genre)
    return genre