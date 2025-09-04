
import mimetypes
import os
import uuid
from datetime import datetime
from typing import Tuple
import boto3
from botocore.client import Config
from fastapi import HTTPException
from app.core.config import settings

_s3 = boto3.client("s3", region_name=settings.AWS_REGION, config=Config(s3={"addressing_style": "virtual"}))

def make_object_key(user_id: int, filename: str) -> str:
    date_path = datetime.utcnow().strftime("%Y/%m/%d")
    name, ext = os.path.splitext(filename)
    ext = ext or mimetypes.guess_extension(mimetypes.guess_type(filename)[0] or "") or ""
    return f"{settings.S3_PREFIX.rstrip('/')}/{user_id}/{date_path}/{uuid.uuid4().hex}{ext}"

def presign_post(key: str, content_type: str, max_bytes: int | None = None) -> Tuple[str, dict]:
    if not max_bytes:
        max_bytes = settings.S3_MAX_BYTES
    try:
        conditions = [
            {"Content-Type": content_type},
            ["content-length-range", 1, max_bytes],
            ["starts-with", "$key", key.rsplit("/", 1)[0] + "/"],
        ]
        fields = {"Content-Type": content_type, "acl": "private"}
        resp = _s3.generate_presigned_post(
            Bucket=settings.S3_BUCKET,
            Key=key,
            Fields=fields,
            Conditions=conditions,
            ExpiresIn=settings.S3_PRESIGN_EXP,
        )
        return resp["url"], resp["fields"]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create presigned POST: {e}")

def head_object(key: str) -> dict | None:
    try:
        resp = _s3.head_object(Bucket=settings.S3_BUCKET, Key=key)
        return resp
    except Exception:
        return None

def presign_get_url(key: str, expires: int = 300) -> str:
    return _s3.generate_presigned_url(
        ClientMethod="get_object",
        Params={"Bucket": settings.S3_BUCKET, "Key": key},
        ExpiresIn=expires,
    )
