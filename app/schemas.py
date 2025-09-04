
from pydantic import BaseModel, EmailStr, Field
from datetime import datetime

class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class UserOut(BaseModel):
    id: int
    email: EmailStr
    is_active: bool
    created_at: datetime
    model_config = {"from_attributes": True}

class PresignIn(BaseModel):
    filename: str
    content_type: str
    content_length: int | None = None

class PresignOut(BaseModel):
    url: str
    fields: dict
    key: str
    expires_in: int

class ConfirmIn(BaseModel):
    key: str

class MediaOut(BaseModel):
    id: int
    key: str
    content_type: str | None
    size_bytes: int | None
    etag: str | None
    status: str
    created_at: datetime
    model_config = {"from_attributes": True}
