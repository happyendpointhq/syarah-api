"""Track saved Syarah cars: price changes, bookings and cars that are gone.

    python watchlist.py add 322046 319177 318888
    python watchlist.py check

/cars-by-ids refreshes up to 100 cars in one call. The last seen state of each car is kept
in watchlist.json next to the script, so run `check` daily (cron, a GitHub Action).
"""

import json
import os
import sys
from datetime import date

from client import facts, get

STATE = os.environ.get("WATCHLIST") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "watchlist.json")
watch = json.load(open(STATE)) if os.path.exists(STATE) else {}

command, ids = (sys.argv[1] if len(sys.argv) > 1 else "check"), sys.argv[2:]
if command == "add":
    for car_id in ids:
        watch.setdefault(car_id, {})
if not watch:
    raise SystemExit("The watchlist is empty: python watchlist.py add <car_id> ...")

ids = list(watch)
for start in range(0, len(ids), 100):
    data = get("/cars-by-ids", car_ids=",".join(ids[start : start + 100]))
    for car in data["cars"]:
        now, before = facts(car), watch.get(car["id"], {})
        name = " ".join(str(x) for x in (now["year"], now["make"], now["model"], now["trim"]) if x)
        label = f"{name} ({car['id']})"
        if not before:
            print(f"added    {label}: {now['price']:,} SAR")
        elif now["price"] != before["price"]:
            change = now["price"] - before["price"]
            print(f"price    {label}: {before['price']:,} -> {now['price']:,} SAR ({change:+,}) since {before['seen']}")
        if now["booked"] and not before.get("booked"):
            print(f"booked   {label}")
        watch[car["id"]] = {"price": now["price"], "booked": now["booked"], "seen": str(date.today())}
    # Sold or removed cars return no card. /car-details can still say whether it sold.
    for car_id in data["not_found_ids"]:
        entry = watch.setdefault(car_id, {})
        if entry.get("status") != "gone":
            print(f"gone     {car_id} (sold or removed)")
            entry["status"] = "gone"

json.dump(watch, open(STATE, "w"), indent=2)
print(f"{len(watch)} cars on the watchlist")
