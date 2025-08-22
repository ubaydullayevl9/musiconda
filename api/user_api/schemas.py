from pydantic import BaseModel, EmailStr
from typing import Optional


class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

# ✅ схема для возврата пользователя (чтобы не показывать пароль)
class UserRead(BaseModel):
    id: int
    username: str
    email: str

    class Config:
        orm_mode = True  # позволяет работать напрямую с SQLAlchemy-моделью