from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from controllers import genre_controller
from database.database import get_db
from schemas.genre_schema import GenreCreate, GenreRead, GenreUpdate


router = APIRouter(
    prefix="/genres",
    tags=["Genres"]
)


@router.get("", response_model=list[GenreRead])
def list_genres(db: Session = Depends(get_db)):
    return genre_controller.list_genres(db)


@router.get("/{genre_id}", response_model=GenreRead)
def get_genre(genre_id: int, db: Session = Depends(get_db)):
    return genre_controller.get_genre(db, genre_id)


@router.post("", response_model=GenreRead, status_code=status.HTTP_201_CREATED)
def create_genre(data: GenreCreate, db: Session = Depends(get_db)):
    return genre_controller.create_genre(db, data)


@router.patch("/{genre_id}", response_model=GenreRead)
def update_genre(genre_id: int, data: GenreUpdate, db: Session = Depends(get_db)):
    return genre_controller.update_genre(db, genre_id, data)


@router.delete("/{genre_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_genre(genre_id: int, db: Session = Depends(get_db)) -> None:
    genre_controller.delete_genre(db, genre_id)
