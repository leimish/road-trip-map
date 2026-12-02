"""Access to the road trip database."""

import sqlite3
from pathlib import Path

from stops import Stop

DB_FILE = Path(__file__).parent / "trips.db"

SCHEMA = """
CREATE TABLE stops (
    id          INTEGER PRIMARY KEY,
    position    INTEGER NOT NULL UNIQUE,
    name        TEXT    NOT NULL,
    lat         REAL    NOT NULL,
    lon         REAL    NOT NULL,
    description TEXT    NOT NULL DEFAULT ''
);
"""


def create_table(connection: sqlite3.Connection) -> None:
    """Create the stops table. Fails if it already exists."""
    connection.execute(SCHEMA)


def load_stops(connection: sqlite3.Connection) -> list[Stop]:
    """Return all the stops, in travel order."""
    rows = connection.execute(
        "SELECT name, lat, lon, description FROM stops ORDER BY position"
    ).fetchall()
    return [
        Stop(name=name, lat=lat, lon=lon, description=description)
        for name, lat, lon, description in rows
    ]
