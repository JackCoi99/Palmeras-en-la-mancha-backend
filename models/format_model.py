from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from database.database import Base


class Format(Base):
    __tablename__ = "formats"

    id = Column(Integer, primary_key=True, autoincrement=True)

    name = Column(
        String(100, collation="UNICODE_NOCASE"),
        nullable=False,
        unique=True
    )

    album_formats = relationship(
        "AlbumFormat",
        back_populates="format",
        passive_deletes="all",
    )
