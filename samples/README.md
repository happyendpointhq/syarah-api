# Sample responses

Example `200` responses for seven Syarah API endpoints, copied from the API's public
documentation. Long arrays are cut to their first three items, and the sales phone and
WhatsApp fields are removed. Field names and values are otherwise unchanged. File names
follow the endpoint path.

| File | Request |
|---|---|
| `makes.json` | `GET /makes` |
| `models.json` | `GET /models?make_id=4` |
| `search.json` | `GET /search` (listing cards) |
| `car-details.json` | `GET /car-details?car_id=307081` |
| `cars-by-ids.json` | `GET /cars-by-ids?car_ids=303359,315921,315412,999999999` |
| `price-guide.json` | `GET /price-guide?make_id=4` |
| `similar-cars.json` | `GET /similar-cars?car_id=308049` |

They are useful for writing parsers and tests before you subscribe. Live data changes
daily, so do not hard-code these values.
