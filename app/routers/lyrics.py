from fastapi import APIRouter
from pydantic import BaseModel
from app.services import db, lyrics_provider

router = APIRouter()

class LyricsReq(BaseModel):
    project_id: str; genre: str; vibe: str
    refs: list[str] = []; length_sec: int = 60; age_target: str | None = None

@router.post("/lyrics/generate")
def lyrics(req: LyricsReq):
    res = lyrics_provider.generate_lyrics(req.genre, req.vibe, req.refs, req.length_sec, req.age_target)
    row = db.insert("lyrics", {
        "project_id": req.project_id,
        "prompt": req.model_dump(),
        "text": res["text"],
        "sections": res["sections"]
    })
    return {"lyrics_id": row[0]["id"], **res}