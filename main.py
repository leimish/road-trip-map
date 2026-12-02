"""Build an interactive map of the road trip and open it in the browser."""

import sqlite3
import webbrowser
from pathlib import Path

import folium

from db import DB_FILE, load_stops
from stops import Stop

OUTPUT_FILE = Path(__file__).parent / "map.html"


def build_map(stops: list[Stop]) -> folium.Map:
    """Create a map with a marker for each stop and a line along the route."""
    points = [(stop.lat, stop.lon) for stop in stops]

    # OpenStreetMap's own tile servers block pages opened as a local file
    # (no Referer header), so use Esri's free street map tiles instead.
    trip_map = folium.Map(tiles="Esri.WorldStreetMap")

    for number, stop in enumerate(stops, start=1):
        folium.Marker(
            location=(stop.lat, stop.lon),
            tooltip=f"{number}. {stop.name}",
            popup=f"<b>{stop.name}</b><br>{stop.description}",
        ).add_to(trip_map)

    folium.PolyLine(points, weight=4, color="blue").add_to(trip_map)

    # Zoom the map so that all the stops are visible.
    trip_map.fit_bounds(points, padding=(30, 30))
    return trip_map


def main() -> None:
    connection = sqlite3.connect(DB_FILE)
    stops = load_stops(connection)
    connection.close()

    trip_map = build_map(stops)
    trip_map.save(OUTPUT_FILE)
    print(f"Map saved to {OUTPUT_FILE}")
    webbrowser.open(OUTPUT_FILE.resolve().as_uri())


if __name__ == "__main__":
    main()
