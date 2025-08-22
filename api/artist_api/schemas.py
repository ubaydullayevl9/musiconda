from pydantic import BaseModel
from typing import Optional

class ArtistCreate(BaseModel):
    name: str
    genre: Optional[str] = None

class ArtistRead(BaseModel):
    id: int
    name: str
    genre: Optional[str] = None

    class Config:
        orm_mode = True