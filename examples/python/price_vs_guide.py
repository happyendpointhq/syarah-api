"""Compare every car of one model on Syarah with Syarah's own price guide.

    python price_vs_guide.py toyota camry

/price-guide publishes the minimum, average and maximum price per model year and trim.
This pages through /search (50 cars per call), matches each car to its year and trim in
the guide, and writes the difference to CSV, cheapest against the guide first.

Read the gap as a ranking, not a discount: when we ran it, every used 2022 and 2023 Camry
LE on sale was priced below the guide's minimum for its trim.
"""

import argparse
import csv

from client import facts, get, make_model_ids

parser = argparse.ArgumentParser()
parser.add_argument("make", nargs="?", default="toyota")
parser.add_argument("model", nargs="?", default="camry")
parser.add_argument("--max-pages", type=int, default=3, help="pages of 50 (1 call each)")
parser.add_argument("--out", default="price_vs_guide.csv")
args = parser.parse_args()

make_id, model_id = make_model_ids(args.make, args.model)


def key(*parts):
    # Guide titles read "Toyota Camry 2025 LE HEV"; car names carry stray spaces.
    return " ".join(" ".join(str(p) for p in parts).lower().split())


# The guide: one entry per model year, each with per-trim rows and a whole-year summary.
guide, year_summary, repeated = {}, {}, set()
for entry in get("/price-guide", make_id=make_id, model_id=model_id)["entries"]:
    year_summary[entry["id"]] = entry["summary"]
    for row in entry["en"]:
        # A trim title can appear twice in one year with different prices; such a trim is
        # ambiguous, so those cars fall back to the model-year summary.
        if key(row["title"]) in guide:
            repeated.add(key(row["title"]))
        guide[key(row["title"])] = row
for title in repeated:
    del guide[title]

cars, page = [], 1
while page <= args.max_pages:
    results = get("/search", make_id=make_id, model_id=model_id, page=page, page_size=50)
    cars += [facts(car) for car in results["products"]]
    if page >= results["total_pages"]:
        break
    page += 1
print(f"{len(cars)} of {results['products_count']} cars read")

rows = []
for car in cars:
    trim_row = guide.get(key(car["make"], car["model"], car["year"], car["trim"]))
    reference = trim_row or year_summary.get(car["year"])
    avg = reference["avg_price"] if reference else None
    rows.append(
        {
            **car,
            "guide_level": "trim" if trim_row else ("year" if reference else "none"),
            "guide_min": reference["min_price"] if reference else None,
            "guide_avg": avg,
            "guide_max": reference["max_price"] if reference else None,
            "vs_guide_avg_pct": round(100 * (car["price"] - avg) / avg, 1) if avg else None,
        }
    )

rows.sort(key=lambda r: (r["vs_guide_avg_pct"] is None, r["vs_guide_avg_pct"] or 0))
with open(args.out, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0]) if rows else ["id"])
    writer.writeheader()
    writer.writerows(rows)

levels = {level: sum(r["guide_level"] == level for r in rows) for level in ("trim", "year", "none")}
below_min = sum(1 for r in rows if r["guide_min"] and r["price"] < r["guide_min"])
print(
    f"Guide match: {levels['trim']} by trim, {levels['year']} by model year only, "
    f"{levels['none']} not covered (the guide covers {len(year_summary)} model years)"
)
print(f"{below_min} cars are priced below the guide's minimum\n")
print("Furthest below the guide average (booked = already reserved by a buyer):")
for r in [r for r in rows if r["vs_guide_avg_pct"] is not None][:10]:
    print(
        f"  {r['vs_guide_avg_pct']:>6}%  {r['price']:>9,} SAR vs {r['guide_avg']:>9,} ({r['guide_level']})  "
        f"{r['year']} {r['trim']:<12} {r['mileage_km'] or 0:>8,} km  {r['condition']}"
        f"{'  booked' if r['booked'] else ''}"
    )
print(f"\nWrote {len(rows)} rows to {args.out}")
