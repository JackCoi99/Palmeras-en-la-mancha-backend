from sqlalchemy import Column, Integer, String

from database.database import Base


class Artist(Base):
    __tablename__ = "artists"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(200, collation="UNICODE_NOCASE"), nullable=False, unique=True)
    birth_year = Column(Integer, nullable=True)
    formation_year = Column(Integer, nullable=True)
