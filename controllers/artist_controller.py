from sqlite3 import SQLITE_CONSTRAINT_UNIQUE

from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from models.artist_model import Artist
from schemas.artist_schema import ArtistCreate


def list_artists(db: Session) -> list[Artist]:
    return db.query(Artist).order_by(Artist.name).all()


def create_artist(db: Session, data: ArtistCreate) -> Artist:
    artist = Artist(
        name=data.name,
        birth_year=data.birth_year,
        formation_year=data.formation_year,
    )
    db.add(artist)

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