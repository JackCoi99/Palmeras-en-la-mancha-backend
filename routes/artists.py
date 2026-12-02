from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from controllers import artist_controller
from database.database import get_db
from schemas.artist_schema import ArtistCreate, ArtistRead, ArtistUpdate


router = APIRouter(
    prefix="/artists",
    tags=["Artists"]
)


@router.get("", response_model=list[ArtistRead])
def list_artists(db: Session = Depends(get_db)):
    return artist_controller.list_artists(db)


@router.get("/{artist_id}", response_model=ArtistRead)
def get_artist(artist_id: int, db: Session = Depends(get_db)):
    return artist_controller.get_artist(db, artist_id)


@router.post("", response_model=ArtistRead, status_code=status.HTTP_201_CREATED)
def create_artist(data: ArtistCreate, db: Session = Depends(get_db)):
    return artist_controller.create_artist(db, data)


@router.patch("/{artist_id}", response_model=ArtistRead)
def update_artist(artist_id: int, data: ArtistUpdate, db: Session = Depends(get_db)):
    return artist_controller.update_artist(db, artist_id, data)


@router.delete("/{artist_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_artist(artist_id: int, db: Session = Depends(get_db)) -> None:
    artist_controller.delete_artist(db, artist_id)
