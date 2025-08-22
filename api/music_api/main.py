from fastapi import APIRouter, UploadFile, File, Form, HTTPException, Depends
from sqlalchemy.orm import Session
import os
from db import get_db
from api.music_api.schemas import MusicCreate, MusicRead
from db.musicservice import create_music_db, get_all_music_db, get_exact_music_db, delete_exact_music_db


music_router = APIRouter(prefix="/music", tags=["Music API"])



UPLOAD_DIR = "static/music"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# -------------------- /add --------------------
@music_router.post("/add", response_model=MusicRead)
async def add_music_api(
    title: str = Form(...),
    duration: int = Form(...),
    artist_id: int = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    # Проверяем формат файла
    if not file.filename.endswith(".mp3"):
        raise HTTPException(status_code=400, detail="Только mp3 файлы разрешены!")

    # Сохраняем файл в static/music
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    # Создаем запись в базе
    music_obj = create_music_db(
        title=title,
        duration=duration,
        artist_id=artist_id,
        file_path=file_path
    )

    return MusicRead.model_validate(music_obj)


@music_router.get("/all", response_model=list[MusicRead])
async def get_all_music_api():
    return get_all_music_db()

@music_router.get("/{music_id}", response_model=MusicRead)
async def get_exact_music_api(music_id: int):
    return get_exact_music_db(music_id)

@music_router.delete("/{music_id}")
async def delete_exact_music_api(music_id: int):
    deleted = delete_exact_music_db(music_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Music not found")
    return {"status": "deleted"}

