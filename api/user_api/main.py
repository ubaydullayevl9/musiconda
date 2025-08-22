from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db import get_db
from api.user_api.schemas import UserCreate, UserRead
from db.userservice import create_user_db, get_all_users_db, get_user_by_id_db, delete_user_db

user_router = APIRouter(prefix="/user", tags=["User API"])

@user_router.post("/create", response_model=UserRead)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    return create_user_db(db, user)

@user_router.get("/all", response_model=list[UserRead])
def get_all_users(db: Session = Depends(get_db)):
    return get_all_users_db(db)

@user_router.get("/{user_id}", response_model=UserRead)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = get_user_by_id_db(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@user_router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    deleted = delete_user_db(db, user_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "User deleted successfully"}