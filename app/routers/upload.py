from fastapi import APIRouter, File, UploadFile, Form
from app.services import storage, db

router = APIRouter()

@router.post("/upload")
async def upload_media(
    file: UploadFile = File(...),
    project_id: str = Form(...),
    user_id: str = Form("demo-user")
):
    data = await file.read()
    asset_id, key, url = storage.put_bytes(f"projects/{project_id}/uploads", file.filename, data, file.content_type)
    row = db.insert("media_assets", {
        "id": asset_id, "user_id": user_id, "project_id": project_id,
        "kind": "audio" if file.content_type.startswith("audio") else "video",
        "role": "upload", "path": key, "meta": {}
    })
    return {"asset_id": asset_id, "path": key, "url": url, "db": row}