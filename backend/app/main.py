
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import json, pathlib   # ✅ added these
from app.routes import health, expenses, ai_query, analytics, policies, tts
from app.config import settings

app = FastAPI(title=settings.APP_NAME, debug=settings.DEBUG)

# CORS - allow localhost and frontend dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # restrict in prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router, prefix="/api")
app.include_router(expenses.router, prefix="/api")
app.include_router(ai_query.router, prefix="/api")
app.include_router(analytics.router, prefix="/api")
app.include_router(policies.router, prefix="/api")
app.include_router(tts.router, prefix="/api")

# --- mount audio static files so /audio/... is served ---
# audio files are expected under backend/app/audio/generated/*.mp3
APP_ROOT = Path(__file__).resolve().parents[1]   # points to backend/app
AUDIO_DIR = APP_ROOT / "audio"

# ensure directory exists
(AUDIO_DIR / "generated").mkdir(parents=True, exist_ok=True)

# mount static files at /audio
app.mount("/audio", StaticFiles(directory=str(AUDIO_DIR)), name="audio")



@app.get("/")
def root():
    return {"message": settings.APP_NAME}

# ✅ Added proper implementation for /api/us_policies
@app.get("/api/us_policies")
def get_us_policies():
    json_dir = pathlib.Path(settings.MOCK_DATA_DIR)   # from config
    path = json_dir / "us_policies.json"
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data
