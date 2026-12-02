from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field, field_validator

from schemas.artist_schema import ArtistRead
from schemas.format_schema import FormatResponse
from schemas.genre_schema import GenreRead


class AlbumFormatBase(BaseModel):
    format_id: int = Field(gt=0)
    price: Decimal = Field(ge=0, max_digits=10, decimal_places=2)


class AlbumFormatCreate(AlbumFormatBase):
    pass


class AlbumFormatRead(AlbumFormatBase):
    model_config = ConfigDict(from_attributes=True)

    format: FormatResponse


class AlbumBase(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    title: str = Field(min_length=1, max_length=200)
    release_year: int | None = Field(default=None, gt=0)
    cover_url: str | None = Field(default=None, min_length=1, max_length=2048)
    artist_id: int = Field(gt=0)
    genre_id: int = Field(gt=0)
    songs: list[str] = Field(default_factory=list)


class AlbumCreate(AlbumBase):
    formats: list[AlbumFormatCreate] = Field(default_factory=list)


class AlbumFormatsUpdate(BaseModel):
    formats: list[AlbumFormatCreate]


class AlbumUpdate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    title: str | None = Field(default=None, min_length=1, max_length=200)
    release_year: int | None = Field(default=None, gt=0)
    cover_url: str | None = Field(default=None, min_length=1, max_length=2048)
    artist_id: int | None = Field(default=None, gt=0)
    genre_id: int | None = Field(default=None, gt=0)
    songs: list[str] = Field(default_factory=list)

    @field_validator("title", "artist_id", "genre_id")
    @classmethod
    def reject_null(cls, value: str | int | None) -> str | int:
        if value is None:
            raise ValueError("This field cannot be null")
        return value


class AlbumRead(AlbumBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    artist: ArtistRead
    genre: GenreRead
    formats: list[AlbumFormatRead]


class AlbumListItem(AlbumRead):
    min_price: str | None


class AlbumPage(BaseModel):
    items: list[AlbumListItem]
    total: int
    skip: int
    limit: int


class AlbumGenrePage(BaseModel):
    items: list[AlbumListItem]
    skip: int
    limit: int
