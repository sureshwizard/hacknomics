# backend/app/routes/expenses.py
from fastapi import APIRouter, UploadFile, File, Request, HTTPException
from fastapi.responses import JSONResponse
import csv, io, pathlib, json
from app.config import settings

router = APIRouter()
APP_DIR = pathlib.Path(__file__).resolve().parents[1]
MOCK_DIR = APP_DIR / "mock_data"
LAST_UPLOAD_PATH = MOCK_DIR / "last_uploaded.csv"
EXP_STORE = MOCK_DIR / "expenses_store.json"

def parse_csv_string_to_rows(s: str):
    reader = csv.DictReader(io.StringIO(s))
    rows = []
    for r in reader:
        # normalize keys & cast amount
        row = {
            "date": r.get("date") or r.get("Date") or "",
            "category": (r.get("category") or r.get("Category") or "").strip(),
            "amount": float(r.get("amount") or 0),
            "note": r.get("note") or r.get("Note") or ""
        }
        rows.append(row)
    return rows

def build_summary_from_rows(rows):
    total = 0
    cats = {}
    for r in rows:
        amt = r.get("amount", 0) or 0
        total += amt
        cat = r.get("category", "Unknown")
        cats[cat] = cats.get(cat, 0) + amt
    return {
        "rows_uploaded": len(rows),
        "total_amount": int(total),
        "categories": list(cats.keys()),
        "category_breakdown": cats
    }
@router.get("/expenses")
def list_expenses(limit: int = 100):
    """
    Returns parsed expense rows from persistence (expenses_store.json).
    If not present, falls back to summary.json.
    """
    try:
        if EXP_STORE.exists():
            with open(EXP_STORE, "r", encoding="utf-8") as f:
                rows = json.load(f)
            # support limit param
            return {"count": len(rows), "rows": rows[:limit]}
    except Exception:
        pass

    # fallback - return summary mock if store missing
    try:
        p = pathlib.Path(settings.MOCK_DATA_DIR) / "summary.json"
        if p.exists():
            with p.open("r", encoding="utf-8") as f:
                return json.load(f)
    except Exception:
        pass

    return {"count": 0, "rows": []}

@router.post("/upload_csv")
async def upload_csv(request: Request, file: UploadFile | None = File(None)):
    # 1) If multipart file provided, read & save it
    if file is not None:
        content = await file.read()
        # save copy for later queries
        try:
            with open(LAST_UPLOAD_PATH, "wb") as f:
                f.write(content)
        except Exception:
            pass
        try:
            s = content.decode("utf-8")
        except:
            s = content.decode("latin1")
        rows = parse_csv_string_to_rows(s)
        # persist rows to JSON store
        try:
            with open(EXP_STORE, "w", encoding="utf-8") as jf:
                json.dump(rows, jf, ensure_ascii=False, indent=2)
        except Exception:
            pass
        summary = build_summary_from_rows(rows)
        return JSONResponse({"status": "success", **summary})

    # 2) text/csv body support (optional)
    content_type = request.headers.get("content-type", "")
    if "text/csv" in content_type:
        body_bytes = await request.body()
        try:
            with open(LAST_UPLOAD_PATH, "wb") as f:
                f.write(body_bytes)
        except Exception:
            pass
        try:
            s = body_bytes.decode("utf-8")
        except:
            s = body_bytes.decode("latin1")
        rows = parse_csv_string_to_rows(s)
        with open(EXP_STORE, "w", encoding="utf-8") as jf:
            json.dump(rows, jf, ensure_ascii=False, indent=2)
        summary = build_summary_from_rows(rows)
        return JSONResponse({"status": "success", **summary})

    # 3) JSON with csv_text
    try:
        body = await request.json()
        csv_text = body.get("csv_text")
        if csv_text:
            with open(LAST_UPLOAD_PATH, "w", encoding="utf-8") as f:
                f.write(csv_text)
            rows = parse_csv_string_to_rows(csv_text)
            with open(EXP_STORE, "w", encoding="utf-8") as jf:
                json.dump(rows, jf, ensure_ascii=False, indent=2)
            summary = build_summary_from_rows(rows)
            return JSONResponse({"status": "success", **summary})
    except Exception:
        pass

    raise HTTPException(status_code=422, detail="No CSV file found. Upload as multipart/form-data (field 'file'), or send raw text/csv body, or JSON with 'csv_text'.")
