from pydantic import BaseModel


class PlaylistCreate(BaseModel):
    name: str
    user_id: int

class PlaylistRead(BaseModel):
    id: int
    name: str
    user_id: int

    class Config:
        orm_mode = True