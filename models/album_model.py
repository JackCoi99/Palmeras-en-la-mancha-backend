from sqlalchemy import Column, ForeignKey, Integer, String, JSON
from sqlalchemy.orm import relationship

from database.database import Base
from models.album_format_model import AlbumFormat
from models.artist_model import Artist
from models.genre_model import Genre


class Album(Base):
    __tablename__ = "albums"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(200), nullable=False)
    release_year = Column(Integer, nullable=True)
    cover_url = Column(String(2048), nullable=True)
    artist_id = Column(Integer, ForeignKey("artists.id"), nullable=False)
    genre_id = Column(Integer, ForeignKey("genres.id"), nullable=False)
    songs = Column(JSON, nullable=False, default=list)

    artist = relationship(Artist, lazy="joined")
    genre = relationship(Genre, lazy="joined")

    formats = relationship(
        AlbumFormat,
        back_populates="album",
        lazy="selectin",
        cascade="all, delete-orphan",
    )