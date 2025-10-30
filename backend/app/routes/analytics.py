from fastapi import APIRouter
import pathlib, json
from app.config import settings

router = APIRouter()

def _load_mock(name: str):
    p = pathlib.Path(settings.MOCK_DATA_DIR) / name
    with p.open("r", encoding="utf-8") as f:
        return json.load(f)

@router.get("/summary")
def summary(year: int = 2025, month: int = 10):
    return _load_mock("summary.json")

@router.get("/loan_score")
def loan_score():
    return _load_mock("loan_score.json")

@router.get("/cashflow")
def cashflow(period: int = 14):
    return _load_mock("cashflow.json")

@router.get("/benchmark")
def benchmark():
    return _load_mock("benchmark.json")

@router.get("/chart")
def chart():
    return _load_mock("chart_data.json")

@router.get("/snapshot")
def snapshot():
    return _load_mock("snapshot.json")
