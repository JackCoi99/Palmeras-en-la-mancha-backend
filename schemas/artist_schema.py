from pydantic import BaseModel, ConfigDict, Field, field_validator


class ArtistCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    name: str = Field(min_length=1, max_length=200)
    birth_year: int | None = Field(default=None, gt=0)
    formation_year: int | None = Field(default=None, gt=0)


class ArtistRead(ArtistCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int


class ArtistUpdate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    name: str | None = Field(default=None, min_length=1, max_length=200)
    birth_year: int | None = Field(default=None, gt=0)
    formation_year: int | None = Field(default=None, gt=0)

    @field_validator("name")
    @classmethod
    def validate_name(cls, name: str | None) -> str:
        if name is None:
            raise ValueError("Artist name cannot be null")
        return name