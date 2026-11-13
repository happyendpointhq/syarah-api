"""Minimal client for the Syarah API on RapidAPI.

Set RAPIDAPI_KEY in your environment (or in a .env file at the repo root).
"""

import os

import requests

HOST = "syarah.p.rapidapi.com"


def _load_dotenv():
    """Read RAPIDAPI_KEY from a .env in the current folder or the repo root, if present."""
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
    for path in (".env", os.path.join(root, ".env")):
        if os.path.exists(path):
            for line in open(path, encoding="utf-8"):
                key, sep, value = line.strip().partition("=")
                if sep and value and not key.startswith("#"):
                    os.environ.setdefault(key.strip(), value.strip())


_load_dotenv()


def get(path, **params):
    """GET an endpoint and return the `data` object of the response."""
    key = os.environ.get("RAPIDAPI_KEY")
    if not key:
        raise SystemExit("Set RAPIDAPI_KEY first (see .env.example).")
    response = requests.get(
        f"https://{HOST}{path}",
        params={k: v for k, v in params.items() if v is not None},
        headers={"x-rapidapi-host": HOST, "x-rapidapi-key": key},
        timeout=60,
    )
    response.raise_for_status()
    body = response.json()
    if not body.get("success", True):
        raise RuntimeError(f"{path} failed: {body}")
    return body["data"]


def make_model_ids(make, model):
    """Look up the make_id and model_id the searches take, from English names. Two calls;
    cache the ids if you run this often (Toyota is 4, Camry is 695)."""
    makes = get("/makes")["makes"]
    make_row = next((m for m in makes if m["name_en"].strip().lower() == make.lower()), None)
    if not make_row:
        raise SystemExit(f"No make called {make!r} on Syarah.")
    models = get("/models", make_id=make_row["id"])["models"]
    model_row = next((m for m in models if m["name_en"].strip().lower() == model.lower()), None)
    if not model_row:
        raise SystemExit(f"No {make} model called {model!r} on Syarah.")
    return make_row["id"], model_row["id"]


def sar(text):
    """Prices and mileage on listing cards are formatted strings ("86,500")."""
    return int(text.replace(",", "")) if text else None


def facts(car):
    """The plain values of a listing card. g4_data_layer holds the same car as numbers and
    names; names can carry trailing spaces ("Camry ", "GLE HEV "), so they are stripped."""
    g = car["g4_data_layer"]
    return {
        "id": car["id"],
        "year": g["post_year"],
        "make": (g["post_make"] or "").strip(),
        "model": (g["post_model"] or "").strip(),
        "trim": (g["post_ext"] or "").strip(),
        "price": g["post_price"],
        "previous_price": sar(car.get("drop_price")),  # only on discounted cars
        "mileage_km": sar(g["post_mileage"]),
        "condition": g["post_condition"],
        "stock": g["inventory_type_string"],  # "Owned" (Syarah's own) or "Dealer"
        "city": g["post_city"],
        "fuel": g["post_fuel"],
        "booked": car["is_booked"],
        "url": "https://syarah.com" + car["product_url"],
    }
