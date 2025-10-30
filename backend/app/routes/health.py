from fastapi import APIRouter
import json, pathlib
from app.config import settings

router = APIRouter()

def _load_mock(name: str):
    p = pathlib.Path(settings.MOCK_DATA_DIR) / name
    with p.open("r", encoding="utf-8") as f:
        return json.load(f)

@router.get("/health")
def health():
    return _load_mock("health.json")
