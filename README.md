# Road Trip Map

A small Python project that shows the stops of a road trip on an interactive map in the browser.

Each stop gets a marker; hovering shows its name and clicking shows a short description. A line connects the stops in travel order.

Built with [folium](https://python-visualization.github.io/folium/), which turns Python code into a Leaflet map saved as a single HTML file.

## Run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python init_db.py   # once: creates trips.db with the initial stops
python main.py
```

The map is saved to `map.html` and opens in the default browser.

## Run tests

```bash
pip install -r requirements-dev.txt
pytest -v
```

## Change the stops

The stops are stored in a local SQLite database, `trips.db`, in the `stops` table (the schema is in `db.py`). Each row has a `position`, name, latitude, longitude and description; the route follows `position` order.

To change the initial stops, edit `INITIAL_STOPS` in `init_db.py`, delete `trips.db` and run `python init_db.py` again. To add a stop to an existing database:

```bash
sqlite3 trips.db "INSERT INTO stops (position, name, lat, lon, description) VALUES (4, 'Eilat', 29.5577, 34.9519, 'Snorkeling in the Red Sea.');"
```
