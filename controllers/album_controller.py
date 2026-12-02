from fastapi import HTTPException, status
from sqlalchemy import or_, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from models.album_format_model import AlbumFormat
from models.album_model import Album
from models.artist_model import Artist
from models.format_model import Format
from models.genre_model import Genre
from schemas.album_schema import (
    AlbumCreate,
    AlbumFormatCreate,
    AlbumGenrePage,
    AlbumListItem,
    AlbumPage,
    AlbumUpdate,
)


def _commit(db: Session, detail: str) -> None:
    try:
        db.commit()
    except IntegrityError as error:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=detail,
        ) from error


def _escape_like(term: str) -> str:
    term = term.replace("\\", "\\\\")
    term = term.replace("%", "\\%")
    term = term.replace("_", "\\_")
    return f"%{term}%"


def list_albums(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    q: str | None = None,
    format_id: int | None = None,
    artist_id: int | None = None,
    genre_id: int | None = None,
) -> AlbumPage:
    query = db.query(Album)

    if q and q.strip():
        pattern = _escape_like(q.strip())
        query = query.filter(
            or_(
                Album.title.ilike(pattern, escape="\\"),
                Album.artist.has(Artist.name.ilike(pattern, escape="\\")),
                Album.genre.has(Genre.type.ilike(pattern, escape="\\")),
                Album.formats.any(
                    AlbumFormat.format.has(
                        Format.name.ilike(pattern, escape="\\")
                    )
                ),
            )
        )

    if format_id is not None:
        query = query.filter(Album.formats.any(format_id=format_id))

    if artist_id is not None:
        query = query.filter(Album.artist_id == artist_id)

    if genre_id is not None:
        query = query.filter(Album.genre_id == genre_id)

    total = query.count()
    albums = query.order_by(Album.id).offset(skip).limit(limit).all()
    results = []

    for album in albums:
        min_price = min(
            (edition.price for edition in album.formats),
            default=None,
        )

        results.append(
            AlbumListItem(
                id=album.id,
                title=album.title,
                artist_id=album.artist_id,
                genre_id=album.genre_id,
                release_year=album.release_year,
                cover_url=album.cover_url,
                artist=album.artist,
                genre=album.genre,
                formats=album.formats,
                songs=album.songs,
                min_price=f"{min_price:.2f}" if min_price is not None else None,
            )
        )

    return AlbumPage(items=results, total=total, skip=skip, limit=limit)


def list_albums_by_genre(
    db: Session,
    genre_id: int,
    skip: int = 0,
    limit: int = 4,
) -> AlbumGenrePage:
    page = list_albums(db, skip=skip, limit=limit, genre_id=genre_id)
    return AlbumGenrePage(items=page.items, skip=page.skip, limit=page.limit)


def get_album(db: Session, album_id: int) -> Album:
    album = db.get(Album, album_id)

    if album is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Album not found",
        )

    return album


def check_album_relations(db: Session, artist_id: int, genre_id: int) -> None:
    if db.get(Artist, artist_id) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Artist not found",
        )

    if db.get(Genre, genre_id) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Genre not found",
        )


def set_album_formats(
    db: Session, album: Album, formats: list[AlbumFormatCreate]
) -> None:
    format_ids = {edition.format_id for edition in formats}

    if len(format_ids) != len(formats):
        raise HTTPException(
            status_code=422,
            detail="Duplicate album format",
        )

    existing_ids = set(
        db.scalars(select(Format.id).where(Format.id.in_(format_ids)))
    )

    if format_ids - existing_ids:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Format not found",
        )

    current_formats = {edition.format_id: edition for edition in album.formats}
    updated_formats = []

    for format_data in formats:
        edition = current_formats.get(format_data.format_id)

        if edition is None:
            edition = AlbumFormat(format_id=format_data.format_id)

        edition.price = format_data.price
        updated_formats.append(edition)

    album.formats = updated_formats


def create_album(db: Session, data: AlbumCreate) -> Album:
    check_album_relations(db, data.artist_id, data.genre_id)

    album = Album(
        title=data.title,
        artist_id=data.artist_id,
        genre_id=data.genre_id,
        release_year=data.release_year,
        cover_url=data.cover_url,
        songs=data.songs,
    )

    set_album_formats(db, album, data.formats)

    db.add(album)
    _commit(db, "Album could not be saved due to a data conflict")
    db.refresh(album)

    return album


def update_album(db: Session, album_id: int, data: AlbumUpdate) -> Album:
    album = get_album(db, album_id)
    changes = data.model_dump(exclude_unset=True)

    check_album_relations(
        db,
        changes.get("artist_id", album.artist_id),
        changes.get("genre_id", album.genre_id),
    )

    for field, value in changes.items():
        setattr(album, field, value)

    _commit(db, "Album could not be updated due to a data conflict")
    db.refresh(album)

    return album


def update_album_formats(
    db: Session, album_id: int, formats: list[AlbumFormatCreate]
) -> Album:
    album = get_album(db, album_id)
    set_album_formats(db, album, formats)
    _commit(db, "Album formats could not be saved due to a data conflict")
    db.refresh(album)
    return album


def delete_album(db: Session, album_id: int) -> None:
    album = get_album(db, album_id)
    db.delete(album)
    _commit(db, "Album could not be deleted due to a data conflict")