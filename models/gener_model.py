from sqlalchemy import Column, Integer, String

from database.database import Base


class Genre(Base):
    __tablename__ = "genres"

    id = Column(Integer, primary_key=True, autoincrement=True)
    type = Column(String(100, collation="UNICODE_NOCASE"), nullable=False, unique=True)
