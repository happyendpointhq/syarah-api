# Syarah API and Scraper

The Syarah API returns Saudi car data from syarah.com as JSON: used and new cars for sale in
Saudi Arabia with prices in SAR, mileage, trim, city and monthly instalments, full car details,
inspection reports, Syarah's published price guide by make, model, year and trim, makes,
models and trims, deals, financing requirements, authorised service centres and the Syarah car
guide's articles. It is a REST API, so you get Syarah listings in your own code without
building and maintaining a Syarah scraper.

Built and maintained by [Happy Endpoint](https://happyendpoint.com/library/syarah-api?utm_source=github&utm_medium=readme&utm_campaign=syarah-api).

- Subscribe and test every endpoint on RapidAPI: https://rapidapi.com/happyendpoint/api/syarah
- Product page: https://happyendpoint.com/library/syarah-api?utm_source=github&utm_medium=readme&utm_campaign=syarah-api

---

## At a glance

| | |
|---|---|
| Base URL | `https://syarah.p.rapidapi.com` |
| Auth | `x-rapidapi-key` and `x-rapidapi-host` headers |
| Endpoints | 29, all `GET` |
| Coverage | Cars for sale on syarah.com across Saudi Arabia (Riyadh, Jeddah, Dammam and other cities) |
| Stock | Syarah's own inspected cars (`Owned`) and partner dealer cars (`Dealer`), used and new |
| Language | `lang=en` or `lang=ar` on most endpoints |
| Page size | `page_size` on `/search`, with `products_count` and `total_pages` |
| Format | JSON, every response wrapped in `{"success": true, "data": {...}}` |

---

## What data you get

**Search**
- Cars for sale by make, model, trim, year, price, mileage, monthly instalment, condition, colour, body, fuel, transmission, drivetrain, engine size, seats and features
- Sort by price, mileage, discount or listing date; filter options with live counts; a pasted syarah.com search link
- Deals and promotions, trend pages and search suggestions

**Cars**
- Listing cards with price, previous price on discounted cars, mileage, city, stock type and whether the car is already booked
- Full car pages: specifications, equipment, gallery and price
- Inspection reports with a score and the state of each inspected body part
- Similar cars, recommended cars, and up to 100 known cars refreshed in one call

**Prices and buying**
- The Syarah price guide: minimum, average and maximum price per model year and trim
- Financing requirements for new and used cars

**Ownership and content**
- Authorised service centres by make and city, oil-change products
- Customer reviews, FAQs and the Syarah car guide's articles, categories and tags

---

## Quick start

### 1. Get an API key

Subscribe on [RapidAPI](https://rapidapi.com/happyendpoint/api/syarah). Current plans are listed there. Copy `.env.example` to `.env` and paste your key.

### 2. Make a request

Searches take ids from `/makes` and `/models` (Toyota is `4`, Camry is `695`). Used cars
are `condition_id=0`:

```bash
curl "https://syarah.p.rapidapi.com/search?make_id=4&model_id=695&condition_id=0&sort=price_asc" \
  -H "x-rapidapi-host: syarah.p.rapidapi.com" \
  -H "x-rapidapi-key: YOUR_RAPIDAPI_KEY"
```

### Python

```bash
pip install -r requirements.txt
cd examples/python
python quickstart.py toyota camry
```

```python
from client import facts, get

results = get("/search", make_id=4, model_id=695, condition_id=0, sort="price_asc")
for car in results["products"]:
    f = facts(car)  # plain numbers and names from the listing card
    print(f["price"], f["year"], f["trim"], f["mileage_km"], f["city"], f["booked"])
```

### JavaScript

```bash
RAPIDAPI_KEY=your_key node examples/javascript/quickstart.mjs 4 695
```

---

## Example response

`GET /search`, trimmed to one car. Values are the example in the API's public documentation.
More responses are in [`samples/`](samples/).

```json
{
  "success": true,
  "data": {
    "products_count": 38,
    "products": [
      {
        "id": "304548",
        "title": "Hyundai Kona Fleet 2024 ",
        "condition_id": "0",
        "sellingprice": "51,800",
        "monthly_installment": "1,118",
        "is_booked": false,
        "product_url": "/en/cardetail/hyundai-kona-used-304548",
        "g4_data_layer": {
          "post_price": 51800,
          "post_make": "Hyundai",
          "post_model": "Kona",
          "post_year": 2024,
          "post_ext": "Fleet",
          "post_condition": "Used",
          "post_city": "Riyadh",
          "post_fuel": "Gasoline",
          "post_mileage": "97,961",
          "inventory_type_string": "Owned"
        }
      }
    ]
  }
}
```

---

## Endpoints

Base URL: `https://syarah.p.rapidapi.com`

### Catalogue

| Endpoint | Returns |
|---|---|
| `GET /makes` | Every make with its id, English and Arabic name and logo |
| `GET /models` | A make's models with their ids |
| `GET /trims` | A model's trims with their ids |

### Search

| Endpoint | Returns |
|---|---|
| `GET /search` | Cars for sale with every filter, sorted by price, mileage, discount or date |
| `GET /search-filters` | The filter options with a live car count for each |
| `GET /search-suggestions` | Up to six suggestions for typed text, or the popular ones |
| `GET /search-by-url` | The cars behind a pasted syarah.com search link |
| `GET /deals` | Current deals and promotions, each with the id that lists its cars |
| `GET /trends` | Curated trend pages, such as a make in a city or a price band |

### Cars

| Endpoint | Returns |
|---|---|
| `GET /car-details` | One car in full: specifications, equipment, price and gallery |
| `GET /car-details-by-url` | The same, from a syarah.com car link |
| `GET /car-inspection-report` | A car's inspection score, inspected body parts and maintenance notes |
| `GET /similar-cars` | Cars similar to one car, as listing cards |
| `GET /cars-by-ids` | The current cards of up to 100 known cars, and the ids that returned nothing |
| `GET /recommended-cars` | The cars the site recommends to a new visitor |

### Prices, financing and ownership

| Endpoint | Returns |
|---|---|
| `GET /price-guide` | Minimum, average and maximum price per model year and trim |
| `GET /financing-requirements` | Conditions and documents for financing a new or used car |
| `GET /oil-products` | Oil-change products on sale |
| `GET /oil-product-details` | One oil-change product in full |
| `GET /service-center-filters` | The makes, cities and dealerships in the service-centre directory |
| `GET /service-centers` | A make's authorised service centres by city and dealership |

### Company and car guide

| Endpoint | Returns |
|---|---|
| `GET /customer-reviews` | Buyers' reviews with rating, city and the car bought |
| `GET /faqs` | The site's questions and answers on buying and paying for a car |
| `GET /articles` | Car guide articles by text, category, tag, author and date |
| `GET /article-details` | One article in full |
| `GET /article-details-by-url` | The same, from a syarah.com/carsguide link |
| `GET /article-categories` | Every car guide category with its article count |
| `GET /article-tags` | Every car guide tag with its article count |
| `GET /status` | Service health |

---

## Things to know about the data

These come from running the examples against the live API on 28 October 2026, on Toyota
Camry listings (107 cars). They are the mistakes that produce wrong numbers rather than
errors.

- **The price guide is not a used-car value.** The guide put the 2022 Camry LE at 108,100 to
  130,525 SAR, while every used 2022 and 2023 LE on sale was priced between 65,000 and 96,500.
  23 of 107 Camrys were below the guide's minimum. Use the guide to rank cars against each
  other, not as a discount.
- **The guide can list a trim twice.** "Toyota Camry 2023 LE" appeared twice for 2023 with
  different prices. `price_vs_guide.py` treats a repeated trim as ambiguous and falls back to
  the model-year summary.
- **The guide covers recent model years only.** It had five (2022 to 2026); older cars have
  nothing to compare against.
- **The cheapest cars are often booked already.** With `sort=price_asc`, available cars come
  first and booked ones after them, and 11 of the 16 cheapest used Camrys were `is_booked`.
  Their price still tells you what sells; keep `is_booked` in your data.
- **Prices on cards are strings.** `sellingprice` is `"86,500"` and `post_mileage` is
  `"92,178"`. `g4_data_layer.post_price` is the same price as a number; `client.sar()` parses
  the rest.
- **Names carry stray spaces.** `post_model` was `"Camry "` and a trim was `"GLE HEV "`.
  Strip before you group or match; `client.facts()` does.
- **"Used" can mean nearly new.** Several 2026 cars listed as Used had 100 km on them.
  Filter on mileage as well as condition if you want genuinely used cars.
- **Two kinds of stock.** 34 of the first 50 Camrys were partner dealer cars and 16 were
  Syarah's own (`inventory_type_string`). They can differ in inspection and warranty.
- **Discounts carry the old price.** `drop_price` (the price before) and `discount` appear only
  on discounted cars; 15 of the first 50 Camrys had one.
- **Sold cars disappear from `/cars-by-ids`.** They come back in `not_found_ids` instead, and
  `/car-details` can still say `is_sold`. `watchlist.py` reports them once as gone.

---

## Examples in this repo

| File | What it does |
|---|---|
| [`examples/python/quickstart.py`](examples/python/quickstart.py) | Used cars of one model, cheapest first, with discounts, stock type and city, then one car in full |
| [`examples/python/price_vs_guide.py`](examples/python/price_vs_guide.py) | Every car of a model against Syarah's price guide for its year and trim, ranked, to CSV |
| [`examples/python/watchlist.py`](examples/python/watchlist.py) | Saved cars checked in one call: price changes, new bookings and cars that are gone |
| [`examples/javascript/quickstart.mjs`](examples/javascript/quickstart.mjs) | The quickstart in Node 18+, no dependencies |
| [`samples/`](samples/) | Documented example responses for seven endpoints |

---

## API or your own Syarah scraper

A homemade syarah.com scraper works until the site changes its pages or blocks the traffic,
and then it returns nothing or the wrong fields. This API returns the same cars as documented
JSON with plain numbers beside the formatted ones, so the work you keep is the analysis, not
the parser. If you need a one-off export or a recurring feed rather than API calls,
[contact us](https://happyendpoint.com/contact?utm_source=github&utm_medium=readme&utm_campaign=syarah-api).

---

## Use it from Claude, Cursor or any MCP client

RapidAPI exposes every endpoint as an MCP tool, so an AI assistant can search Saudi cars
without code:

```json
{
  "mcpServers": {
    "syarah": {
      "command": "npx",
      "args": [
        "mcp-remote",
        "https://mcp.rapidapi.com",
        "--header",
        "x-api-host: syarah.p.rapidapi.com",
        "--header",
        "x-api-key: YOUR_RAPIDAPI_KEY"
      ]
    }
  }
}
```

| Client | Config path |
|---|---|
| Claude Desktop (macOS) | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Claude Desktop (Windows) | `%APPDATA%\Claude\claude_desktop_config.json` |
| Cursor | `~/.cursor/mcp.json` |
| Claude Code | `.mcp.json` in your project root |

---

## FAQ

### Is there a Syarah API?

Syarah does not publish a public developer API for its listings. This API, built and
maintained by Happy Endpoint and independent of Syarah, returns syarah.com cars, details,
inspection reports and the price guide as REST and JSON.

### Can I get Saudi car prices from Syarah?

Yes. `/search` returns every car for sale with its price in SAR, and `/price-guide` returns
Syarah's minimum, average and maximum price per model year and trim.
[`price_vs_guide.py`](examples/python/price_vs_guide.py) puts the two side by side.

### Can I get a car's inspection report?

Yes. `/car-inspection-report` returns the inspection score, the inspected body parts and their
state, and maintenance notes for a car id from `/search`.

### Does it return Arabic as well as English?

Yes. Most endpoints take `lang=en` or `lang=ar`, makes and models carry both names, and the
price guide returns both.

### How do I use the Syarah API in Python?

Install `requests`, set `RAPIDAPI_KEY`, and call the endpoints with the two RapidAPI headers.
[`examples/python/client.py`](examples/python/client.py) is a short client with helpers for
make and model ids and Syarah's formatted prices, and the other scripts in that folder are
ready to run.

### Is there a free Syarah API?

Plans, including what each one allows, are on the
[RapidAPI listing](https://rapidapi.com/happyendpoint/api/syarah), where every endpoint can also
be tested in the browser.

### Where is the documentation?

Every endpoint, parameter and response is documented on the RapidAPI listing, and the endpoint
tables above summarise them. Example responses are in [`samples/`](samples/).

---

## Related repos

- [awesome-alternative-data](https://github.com/happyendpointhq/awesome-alternative-data) - alternative data sources for investment research
- [aqar-api](https://github.com/happyendpointhq/aqar-api) - Saudi property listings from Aqar
- [wasalt-api](https://github.com/happyendpointhq/wasalt-api) - Saudi real estate with REGA licence data
- [uae-real-estate-api](https://github.com/happyendpointhq/uae-real-estate-api) - asking versus paid prices in Dubai

---

## Disclaimer

Happy Endpoint is an independent provider. This project is **not affiliated
with, endorsed by, sponsored by, or connected to** any of the websites,
platforms, retailers, or marketplaces referenced here or reachable through the
underlying APIs.

All product names, brands, trademarks, and registered trademarks are the
property of their respective owners. Any reference to them is descriptive only,
to identify the subject matter of the data, and does not imply any association
or endorsement.

Users are responsible for ensuring their use of any data complies with
applicable laws and the terms of service of the relevant source.

---

## About Happy Endpoint

[Happy Endpoint](https://happyendpoint.com) builds and maintains real-time data
APIs for property portals, retailers, and marketplaces. All APIs are available on
RapidAPI with a free tier.

- Catalogue: [happyendpoint.com/library](https://happyendpoint.com/library)
- Datasets: [happyendpoint.com/datasets](https://happyendpoint.com/datasets)
- Documentation: [docs.happyendpoint.com](https://docs.happyendpoint.com)
- Contact: hello@happyendpoint.com

## Licence

MIT. See [LICENSE](LICENSE).
