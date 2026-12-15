# Haven — HouseRent / Boarding Management

A responsive Flask web interface for the supplied Python billing logic. The original `total.py` and `water_bill.py` calculation functions are retained and used by the web application. Monthly records are stored in SQLite (`houserent.db`).

## Run locally

```bash
cd houserent-management
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

## Current calculation rules from supplied backend

- Fixed rent: LKR 25,000 per month.
- Water: below 20 units = LKR 100; 20–50 units = LKR 300; above 50 units = LKR 500.
- Total = fixed rent + electricity + water charge + other expenses.

## Notes

- `backend.py`, `total.py`, and `water_bill.py` are included from the supplied archive. The web app calls the calculation functions in `total.py` and `water_bill.py`.
- The original backend was command-line based and did not save history. `app.py` adds the HTTP routes and SQLite persistence needed by the web UI.
- This version is intended for a local development environment. Before public deployment, disable Flask debug mode and add authentication, backups, and production server configuration.
