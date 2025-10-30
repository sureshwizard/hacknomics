# small helper to parse CSV and return summary dict
import csv, io
def parse_expense_csv(content: str):
    reader = csv.DictReader(io.StringIO(content))
    rows = list(reader)
    total = 0.0
    cats = {}
    for r in rows:
        try:
            amt = float(r.get("amount", 0))
        except:
            amt = 0.0
        total += amt
        cat = r.get("category", "Unknown")
        cats[cat] = cats.get(cat, 0) + amt
    return {"rows": rows, "total": total, "category_breakdown": cats}
