from pydantic import BaseModel
from typing import Optional

class MusicCreate(BaseModel):
    title: str
    duration: Optional[int] = None
    artist_id: Optional[int]
    file_path: Optional[str] = None

class MusicRead(BaseModel):
    id: int
    title: str
    duration: Optional[int] = None
    artist_id: Optional[int]
    file_path: Optional[str] = None

    model_config = {
        "from_attributes": True
    }