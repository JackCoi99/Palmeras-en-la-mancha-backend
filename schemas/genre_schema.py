from pydantic import AliasChoices, BaseModel, ConfigDict, Field


class GenreCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    name: str = Field(min_length=1, max_length=100)


class GenreRead(GenreCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str = Field(
        min_length=1,
        max_length=100,
        validation_alias=AliasChoices("name", "type"),
    )