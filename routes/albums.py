from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from controllers import album_controller
from database.database import get_db
from schemas.album_schema import (
    AlbumCreate,
    AlbumFormatsUpdate,
    AlbumGenrePage,
    AlbumPage,
    AlbumRead,
    AlbumUpdate,
)


router = APIRouter(
    prefix="/albums",
    tags=["Albums"]
)


@router.post("/", response_model=AlbumRead, status_code=status.HTTP_201_CREATED)
def create_album(album_data: AlbumCreate, db: Session = Depends(get_db)):
    return album_controller.create_album(db, album_data)


@router.get("/", response_model=AlbumPage)
def list_albums(
    skip: int = Query(0, ge=0),
    limit: int = Query(16, ge=1, le=100),
    q: str | None = Query(None, min_length=1, max_length=200),
    format_id: int | None = Query(None, gt=0),
    artist_id: int | None = Query(None, gt=0),
    genre_id: int | None = Query(None, gt=0),
    db: Session = Depends(get_db)
):
    return album_controller.list_albums(
        db,
        skip=skip,
        limit=limit,
        q=q,
        format_id=format_id,
        artist_id=artist_id,
        genre_id=genre_id,
    )


@router.get("/genre/{genre_id}", response_model=AlbumGenrePage)
def list_albums_by_genre(
    genre_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(4, ge=1, le=100),
    db: Session = Depends(get_db)
):
    return album_controller.list_albums_by_genre(
        db,
        genre_id,
        skip=skip,
        limit=limit,
    )


@router.get("/{album_id}", response_model=AlbumRead)
def get_album(album_id: int, db: Session = Depends(get_db)):
    return album_controller.get_album(db, album_id)


@router.patch("/{album_id}", response_model=AlbumRead)
def update_album(
    album_id: int,
    album_data: AlbumUpdate,
    db: Session = Depends(get_db)
):
    return album_controller.update_album(db, album_id, album_data)


@router.put("/{album_id}/formats", response_model=AlbumRead)
def update_album_formats(
    album_id: int,
    formats_data: AlbumFormatsUpdate,
    db: Session = Depends(get_db)
):
    return album_controller.update_album_formats(db, album_id, formats_data.formats)


@router.delete("/{album_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_album(album_id: int, db: Session = Depends(get_db)):
    album_controller.delete_album(db, album_id)
