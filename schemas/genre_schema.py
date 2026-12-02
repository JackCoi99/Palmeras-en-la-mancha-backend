from pydantic import BaseModel, ConfigDict, Field, field_validator


class GenreCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    type: str = Field(min_length=1, max_length=100)


class GenreUpdate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    type: str | None = Field(default=None, min_length=1, max_length=100)

    @field_validator("type")
    @classmethod
    def validate_type(cls, value: str | None) -> str:
        if value is None:
            raise ValueError("Genre type cannot be null")
        return value


class GenreRead(GenreCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    