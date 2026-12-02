from sqlite3 import SQLITE_CONSTRAINT_FOREIGNKEY, SQLITE_CONSTRAINT_UNIQUE

from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from models.genre_model import Genre
from schemas.genre_schema import GenreCreate


def list_genres(db: Session) -> list[Genre]:
    return db.query(Genre).order_by(Genre.type).all()


def get_genre(db: Session, genre_id: int) -> Genre:
    genre = db.get(Genre, genre_id)
    if genre is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Genre not found",
        )
    return genre


def create_genre(db: Session, data: GenreCreate) -> Genre:
    genre = Genre(type=data.name)
    db.add(genre)
    return _save_genre(db, genre)


def update_genre(db: Session, genre_id: int, data: GenreCreate) -> Genre:
    genre = get_genre(db, genre_id)
    genre.type = data.name
    return _save_genre(db, genre)


def delete_genre(db: Session, genre_id: int) -> None:
    genre = get_genre(db, genre_id)
    db.delete(genre)

    try:
        db.commit()
    except IntegrityError as error:
        db.rollback()
        if getattr(error.orig, "sqlite_errorcode", None) == SQLITE_CONSTRAINT_FOREIGNKEY:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Genre is referenced by other records",
            ) from error
        raise


def _save_genre(db: Session, genre: Genre) -> Genre:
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