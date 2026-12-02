
from pydantic import BaseModel, ConfigDict, Field


class FormatBase(BaseModel):
    name: str = Field(min_length=1, max_length=50)


class FormatCreate(FormatBase):
    pass


class FormatUpdate(BaseModel):
    name: str = Field(min_length=1, max_length=50)


class FormatResponse(FormatBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
