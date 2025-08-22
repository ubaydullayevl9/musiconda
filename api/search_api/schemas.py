from pydantic import BaseModel
from typing import Optional


class SearchQuery(BaseModel):
    title: Optional[str] = None
    artist: Optional[str] = None