
from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field, Relationship

class User(SQLModel, table=True):
    __tablename__ = "users"
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(index=True, unique=True, max_length=255)
    hashed_password: str
    is_active: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)

    media: list["MediaObject"] = Relationship(back_populates="owner")

class MediaObject(SQLModel, table=True):
    __tablename__ = "media_objects"
    id: Optional[int] = Field(default=None, primary_key=True)
    owner_id: int = Field(foreign_key="users.id")
    key: str = Field(index=True)
    content_type: Optional[str] = None
    size_bytes: Optional[int] = None
    etag: Optional[str] = None
    status: str = Field(default="available", max_length=32)
    created_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)

    owner: Optional[User] = Relationship(back_populates="media")
