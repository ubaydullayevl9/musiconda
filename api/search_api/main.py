from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db import get_db
from api.search_api.schemas import SearchQuery
from db.searchservice import search_music

search_router = APIRouter(prefix="/search", tags=["Search"])

@search_router.post("/")
def search(query: SearchQuery, db: Session = Depends(get_db)):
    return search_music(db, query)