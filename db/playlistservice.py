from db import get_db
from db.models import Playlist

def create_playlist_db(name: str, user_id: int):
    db = next(get_db())
    new_playlist = Playlist(name=name, user_id=user_id)
    db.add(new_playlist)
    db.commit()
    db.refresh(new_playlist)
    return new_playlist

def get_all_playlists_db():
    db = next(get_db())
    return db.query(Playlist).all()

def get_exact_playlist_db(playlist_id: int):
    db = next(get_db())
    return db.query(Playlist).filter_by(id=playlist_id).first()

def search_playlist_db(query: str):
    db = next(get_db())
    results = db.query(Playlist).filter(Playlist.name.ilike(f"%{query}%")).all()
    db.close()
    return results