from fastapi import APIRouter, Query
from app.config import settings

router = APIRouter()

@router.get("/tts")
def tts(text: str = Query("You can save ₹2,200 this month by delaying one bulk purchase.")):
    # returns stubbed path
    return {"status": "success", "file": "/audio/generated/tts_demo.mp3", "duration_seconds": 3.2}
