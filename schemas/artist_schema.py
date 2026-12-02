from pydantic import BaseModel, ConfigDict, Field


class ArtistCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    name: str = Field(min_length=1, max_length=200)
    birth_year: int | None = Field(default=None, gt=0)
    formation_year: int | None = Field(default=None, gt=0)


class ArtistRead(ArtistCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int