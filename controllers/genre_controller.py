from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from models.genre_model import Genre
from schemas.genre_schema import GenreCreate, GenreUpdate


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
    genre = Genre(type=data.type)
    db.add(genre)
    return _save_genre(db, genre)


def update_genre(db: Session, genre_id: int, data: GenreUpdate) -> Genre:
    genre = get_genre(db, genre_id)
    changes = data.model_dump(exclude_unset=True)

    if "type" in changes:
        genre.type = changes["type"]

    return _save_genre(db, genre)


def delete_genre(db: Session, genre_id: int) -> None:
    genre = get_genre(db, genre_id)
    db.delete(genre)

    try:
        db.commit()
    except IntegrityError as error:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Genre is referenced by other records",
        ) from error


def _save_genre(db: Session, genre: Genre) -> Genre:
    try:
        db.commit()
    except IntegrityError as error:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Genre already exists",
        ) from error

    db.refresh(genre)
    return genre
