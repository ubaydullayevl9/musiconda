from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from db import Base


# --- USER ---
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String, unique=True, nullable=False)
    email = Column(String, unique=True, nullable=True)
    password = Column(String, nullable=False)

    # связь с плейлистами
    playlists = relationship("Playlist", back_populates="user")


class Playlist(Base):
    __tablename__ = "playlists"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"))

    # связь с User
    user = relationship("User", back_populates="playlists")


# --- ARTIST ---
class Artist(Base):
    __tablename__ = "artists"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, unique=True, nullable=False)
    genre = Column(String, nullable=True)

    # связь с песнями
    songs = relationship("Music", back_populates="artist")


class Music(Base):
    __tablename__ = "music"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String, nullable=False)
    duration = Column(Integer, nullable=True)  # длительность в секундах
    artist_id = Column(Integer, ForeignKey("artists.id"))
    file_path = Column(String, nullable=True)


    # связь с Artist
    artist = relationship("Artist", back_populates="songs")




