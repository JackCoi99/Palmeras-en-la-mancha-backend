from sqlalchemy import Column, Integer, Numeric, ForeignKey

from database.database import Base


class AlbumFormat(Base):
    __tablename__ = "album_formats"

    album_id = Column(
        Integer,
        ForeignKey("albums.id"),
        primary_key=True
    )

    format_id = Column(
        Integer,
        ForeignKey("formats.id"),
        primary_key=True
    )

    price = Column(Numeric(10, 2), nullable=False)