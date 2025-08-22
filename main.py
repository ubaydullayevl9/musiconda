from fastapi import FastAPI, Request, Form, Depends
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from db import Base, engine, get_db
from api.user_api.main import user_router
from api.artist_api.main import artist_router
from api.music_api.main import music_router
from api.playlist_api.main import playlist_router
from api.search_api.schemas import SearchQuery
from db.artistservice import get_all_artists_db
from db.musicservice import get_all_music_db
from db.playlistservice import get_all_playlists_db
from db.searchservice import search_music
from fastapi.staticfiles import StaticFiles

app = FastAPI(docs_url="/docs")

# создаем таблицы
Base.metadata.create_all(bind=engine)

templates = Jinja2Templates(directory="templates")

app.mount("/static", StaticFiles(directory="static"), name= "static")

# подключаем роутеры
app.include_router(user_router)
app.include_router(artist_router)
app.include_router(music_router)
app.include_router(playlist_router)


# ---------------- Главная страница ----------------

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    music_list = get_all_music_db()          # достаём всю музыку
    playlist_list = get_all_playlists_db()   # достаём все плейлисты
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "music_list": music_list,
            "playlist_list": playlist_list,

        }
    )

# ---------------- Поиск ----------------
from db.musicservice import search_music_db
from db.artistservice import search_artist_db
from db.playlistservice import search_playlist_db


@app.get("/search", response_class=HTMLResponse)
def search(request: Request, q: str = ""):
    music_results, artist_results, playlist_results = [], [], []
    if q:
        music_results = search_music_db(q)
        artist_results = search_artist_db(q)
        playlist_results = search_playlist_db(q)

    return templates.TemplateResponse(
        "search.html",
        {
            "request": request,
            "query": q,
            "music_results": music_results,
            "artist_results": artist_results,
            "playlist_results": playlist_results,

        }
    )
