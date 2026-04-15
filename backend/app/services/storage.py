"""S3/MinIO клиент для хранения файлов договоров."""
from __future__ import annotations

from datetime import timedelta
from functools import lru_cache
from io import BytesIO

from minio import Minio
from minio.error import S3Error

from app.core.config import get_settings


@lru_cache
def get_minio_client() -> Minio:
    s = get_settings()
    return Minio(
        s.minio_endpoint,
        access_key=s.minio_root_user,
        secret_key=s.minio_root_password,
        secure=s.minio_secure,
    )


def ensure_bucket() -> None:
    s = get_settings()
    client = get_minio_client()
    if not client.bucket_exists(s.minio_bucket):
        client.make_bucket(s.minio_bucket)


def put_object(object_key: str, data: bytes, content_type: str) -> None:
    s = get_settings()
    ensure_bucket()
    client = get_minio_client()
    client.put_object(
        bucket_name=s.minio_bucket,
        object_name=object_key,
        data=BytesIO(data),
        length=len(data),
        content_type=content_type,
    )


def presigned_get_url(object_key: str, expires: timedelta = timedelta(hours=1)) -> str | None:
    s = get_settings()
    try:
        return get_minio_client().presigned_get_object(s.minio_bucket, object_key, expires=expires)
    except S3Error:
        return None
