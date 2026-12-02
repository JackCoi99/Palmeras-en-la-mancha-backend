from sqlite3 import SQLITE_CONSTRAINT_FOREIGNKEY, SQLITE_CONSTRAINT_UNIQUE

from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from models.artist_model import Artist
from schemas.artist_schema import ArtistCreate, ArtistUpdate


def list_artists(db: Session) -> list[Artist]:
    return db.query(Artist).order_by(Artist.name).all()


def get_artist(db: Session, artist_id: int) -> Artist:
    artist = db.get(Artist, artist_id)
    if artist is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Artist not found",
        )
    return artist


def create_artist(db: Session, data: ArtistCreate) -> Artist:
    artist = Artist(
        name=data.name,
        birth_year=data.birth_year,
        formation_year=data.formation_year,
    )
    db.add(artist)
    return _save_artist(db, artist)


def update_artist(db: Session, artist_id: int, data: ArtistUpdate) -> Artist:
    artist = get_artist(db, artist_id)
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(artist, field, value)
    return _save_artist(db, artist)


def delete_artist(db: Session, artist_id: int) -> None:
    artist = get_artist(db, artist_id)
    db.delete(artist)

    try:
        db.commit()
    except IntegrityError as error:
        db.rollback()
        if getattr(error.orig, "sqlite_errorcode", None) == SQLITE_CONSTRAINT_FOREIGNKEY:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Artist is referenced by other records",
            ) from error
        raise


def _save_artist(db: Session, artist: Artist) -> Artist:
    try:
        db.commit()
    except IntegrityError as error:
        db.rollback()
        if getattr(error.orig, "sqlite_errorcode", None) == SQLITE_CONSTRAINT_UNIQUE:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Artist already exists",
            ) from error
        raise

    db.refresh(artist)
    return artist