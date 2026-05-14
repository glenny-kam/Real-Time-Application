from typing import Optional
from pydantic import BaseModel


class RestaurantCreate(BaseModel):
    name: str
    location: str
    description: str | None = None
    image_url:str = None
    


class RestaurantResponse(BaseModel):
    id: int
    name: str
    location: str
    description: str | None = None
    image_url: str | None = None
    class Config:
        from_attributes = True