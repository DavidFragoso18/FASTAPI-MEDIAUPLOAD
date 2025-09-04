
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session, select
from app.schemas import PresignIn, PresignOut, ConfirmIn, MediaOut
from app.services.s3 import make_object_key, presign_post, head_object, presign_get_url
from app.models import MediaObject
from app.deps import get_current_user
from app.db import get_session

router = APIRouter(prefix="/uploads", tags=["uploads"])

@router.post("/presign", response_model=PresignOut)
def create_presigned_post(body: PresignIn, session: Session = Depends(get_session), user=Depends(get_current_user)):
    key = make_object_key(user_id=user.id, filename=body.filename)
    url, fields = presign_post(key=key, content_type=body.content_type)
    return PresignOut(url=url, fields=fields, key=key, expires_in=fields.get("X-Amz-Expires", 0) or 900)

@router.post("/confirm", response_model=MediaOut)
def confirm_upload(body: ConfirmIn, session: Session = Depends(get_session), user=Depends(get_current_user)):
    meta = head_object(body.key)
    if not meta:
        raise HTTPException(status_code=404, detail="Object not found in S3. Did you POST the form?")
    media = MediaObject(
        owner_id=user.id,
        key=body.key,
        content_type=meta.get("ContentType"),
        size_bytes=meta.get("ContentLength"),
        etag=meta.get("ETag", "").strip('"'),
        status="available",
    )
    session.add(media)
    session.commit()
    session.refresh(media)
    return media

@router.get("", response_model=list[MediaOut])
def list_uploads(limit: int = Query(50, ge=1, le=200), offset: int = Query(0, ge=0), session: Session = Depends(get_session), user=Depends(get_current_user)):
    q = select(MediaObject).where(MediaObject.owner_id == user.id).order_by(MediaObject.created_at.desc()).limit(limit).offset(offset)
    return session.exec(q).all()

@router.get("/download-url")
def get_download_url(key: str, user=Depends(get_current_user), session: Session = Depends(get_session)):
    owned = session.exec(select(MediaObject).where(MediaObject.owner_id == user.id, MediaObject.key == key)).first()
    if not owned:
        raise HTTPException(status_code=404, detail="Not found")
    return {"url": presign_get_url(key)}
