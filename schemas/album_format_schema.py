from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class AlbumFormatBase(BaseModel):
    album_id: int = Field(gt=0)
    format_id: int = Field(gt=0)
    price: Decimal = Field(ge=0, max_digits=10, decimal_places=2)


class AlbumFormatCreate(AlbumFormatBase):
    pass


class AlbumFormatUpdate(BaseModel):
    price: Decimal = Field(ge=0, max_digits=10, decimal_places=2)


class AlbumFormatResponse(AlbumFormatBase):
    model_config = ConfigDict(from_attributes=True)
