from sqlalchemy.orm import Session
from sqlalchemy import or_
from db.models import Music, Artist
from api.search_api.schemas import SearchQuery

def search_music(db: Session, search: SearchQuery):
    query = db.query(Music).outerjoin(Artist)

    filters = []

    if search.title:
        filters.append(Music.title.ilike(f"%{search.title.strip()}%"))
    if search.artist:
        filters.append(Artist.name.ilike(f"%{search.artist.strip()}%"))

    if filters:
        query = query.filter(or_(*filters))

    return query.all()