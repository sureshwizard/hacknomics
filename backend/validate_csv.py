# validate_csv.py
import csv
import sys
from collections import Counter, defaultdict

CSV_PATH = "app/mock_data/sample_expenses.csv"  # change path as needed

def normalize_cat(cat: str):
    if cat is None:
        return "unknown"
    s = cat.strip().lower()
    # unify common synonyms
    s = s.replace("cups", "cup").replace("plastic cup", "cup")
    s = s.replace("tea leaves", "tea").replace("coffee powder", "coffee")
    return s

def try_float(x):
    try:
        return float(x)
    except:
        return 0.0

def main(path):
    cat_counts = Counter()
    cat_sums = defaultdict(float)
    rows = 0
    problems = []
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames
        print("Headers detected:", headers)
        for r in reader:
            rows += 1
            cat_raw = r.get("category") or r.get("Category") or ""
            cat = normalize_cat(cat_raw)
            amt = try_float(r.get("amount", 0))
            if amt == 0 and (r.get("amount", "") not in ("0","0.0","0.00")):
                # possible parse problem
                problems.append((rows, r.get("amount")))
            cat_counts[cat] += 1
            cat_sums[cat] += amt

    print(f"\nRows parsed: {rows}")
    if problems:
        print("Rows with suspicious amount values (row#, raw):", problems[:10])
    print("\nTop categories by row count:")
    for cat, cnt in cat_counts.most_common(20):
        print(f"  {cat:20}  rows={cnt:4}  total_amount={cat_sums[cat]:.2f}")

    # show coffee total (any category containing 'coffee')
    coffee_total = sum(v for k,v in cat_sums.items() if "coffee" in k)
    print(f"\nTotal for categories matching 'coffee': {coffee_total:.2f}")

if __name__ == "__main__":
    p = CSV_PATH if len(sys.argv) == 1 else sys.argv[1]
    main(p)
