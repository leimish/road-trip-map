# Road Trip Map

A small Python project that shows the stops of a road trip on an interactive map in the browser.

Each stop gets a marker; hovering shows its name and clicking shows a short description. A line connects the stops in travel order.

Built with [folium](https://python-visualization.github.io/folium/), which turns Python code into a Leaflet map saved as a single HTML file.

## Run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

The map is saved to `map.html` and opens in the default browser.

## Run tests

```bash
pip install -r requirements-dev.txt
pytest -v
```

## Change the stops

Edit the `STOPS` list in `stops.py`. Each stop is a `Stop` dataclass with a name, latitude, longitude and description. The order of the list is the order of the route.
