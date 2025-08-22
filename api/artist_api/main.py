from fastapi import APIRouter, HTTPException
from api.artist_api.schemas import ArtistCreate, ArtistRead
from db.artistservice import create_artist_db, get_all_artists_db, get_exact_artist_db, delete_artist_db

artist_router = APIRouter(prefix="/artist", tags=["Artist API"])

@artist_router.post("/create", response_model=ArtistRead)
async def create_artist(artist: ArtistCreate):
    return create_artist_db(artist.name, artist.genre)

@artist_router.get("/all", response_model=list[ArtistRead])
async def get_all_artists():
    return get_all_artists_db()

@artist_router.get("/{artist_id}", response_model=ArtistRead)
async def get_artist(artist_id: int):
    artist = get_exact_artist_db(artist_id)
    if not artist:
        raise HTTPException(status_code=404, detail="Artist not found")
    return artist

@artist_router.delete("/{artist_id}")
async def delete_artist(artist_id: int):
    deleted = delete_artist_db(artist_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Artist not found")
    return {"status": "deleted"}