from fastapi import APIRouter
from api.playlist_api.schemas import PlaylistCreate, PlaylistRead
from db.playlistservice import create_playlist_db, get_all_playlists_db, get_exact_playlist_db

playlist_router = APIRouter(prefix="/playlist", tags=["Playlist API"])

@playlist_router.post("/add", response_model=PlaylistRead)
async def add_playlist_api(playlist: PlaylistCreate):
    return create_playlist_db(playlist.name, playlist.user_id)

@playlist_router.get("/all", response_model=list[PlaylistRead])
async def get_all_playlists_api():
    return get_all_playlists_db()

@playlist_router.get("/{playlist_id}", response_model=PlaylistRead)
async def get_exact_playlist_api(playlist_id: int):
    return get_exact_playlist_db(playlist_id)