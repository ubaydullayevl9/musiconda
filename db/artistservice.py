from db import get_db
from db.models import Artist

def create_artist_db(name: str, genre: str = None):
    db = next(get_db())
    new_artist = Artist(name=name, genre=genre)
    db.add(new_artist)
    db.commit()
    db.refresh(new_artist)
    return new_artist

def get_all_artists_db():
    db = next(get_db())
    return db.query(Artist).all()

def get_exact_artist_db(artist_id: int):
    db = next(get_db())
    return db.query(Artist).filter(Artist.id == artist_id).first()

def delete_artist_db(artist_id: int):
    db = next(get_db())
    artist = db.query(Artist).filter(Artist.id == artist_id).first()
    if artist:
        db.delete(artist)
        db.commit()
        return True
    return False

def search_artist_db(query: str):
    db = next(get_db())
    results = db.query(Artist).filter(Artist.name.ilike(f"%{query}%")).all()
    db.close()
    return results