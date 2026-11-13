"""Search Syarah for used cars of one model, cheapest first, then open one car.

    python quickstart.py toyota camry
"""

import sys

from client import facts, get, make_model_ids

make = sys.argv[1] if len(sys.argv) > 1 else "toyota"
model = sys.argv[2] if len(sys.argv) > 2 else "camry"

make_id, model_id = make_model_ids(make, model)

# 1. Used cars of that model (condition_id 0 is used, 1 is new), cheapest first.
results = get(
    "/search",
    make_id=make_id,
    model_id=model_id,
    condition_id=0,
    sort="price_asc",
    page_size=20,
)
print(f"{results['title']}\n")
for car in results["products"]:
    f = facts(car)
    was = f" (was {f['previous_price']:,})" if f["previous_price"] else ""
    print(
        f"{f['price']:>9,} SAR{was:<16} {f['year']} {f['trim']:<12} "
        f"{f['mileage_km'] or 0:>8,} km  {f['city']:<8} {f['stock']}"
    )

if not results["products"]:
    raise SystemExit("No cars match.")

# 2. The cheapest car in full.
car = get("/car-details", car_id=results["products"][0]["id"])
details = car["details"]
card = details["details_card"]
print(f"\n{details['title']}")
print(f"{card['make']['name']} {card['model']['name']} {card['years']['name']}, sold: {details['is_sold']}")
print(details["share_link"])
