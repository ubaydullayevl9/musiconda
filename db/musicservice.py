from db import get_db
from db.models import Music, Artist
from sqlalchemy.orm import joinedload

def create_music_db(title: str, duration: int, artist_id: int, file_path: str=None):
    db = next(get_db())
    new_music = Music(title=title, duration=duration, artist_id=artist_id, file_path=file_path)
    db.add(new_music)
    db.commit()
    db.refresh(new_music)
    return new_music

def get_all_music_db():
    db = next(get_db())
    return db.query(Music).all()

def get_exact_music_db(music_id: int):
    db = next(get_db())
    return db.query(Music).filter_by(id=music_id).first()

def delete_exact_music_db(music_id: int):
    db = next(get_db())
    music = db.query(Music).filter_by(id=music_id).first()
    if not music:
        return False  # Трек не найден
    db.delete(music)
    db.commit()
    return True  # Успешно удалено

def search_music_db(query: str):
    db = next(get_db())
    results = db.query(Music).options(joinedload(Music.artist)).filter(
        (Music.title.ilike(f"%{query}%")) |
        (Artist.name.ilike(f"%{query}%"))
    ).join(Artist).all()
    db.close()
    return results