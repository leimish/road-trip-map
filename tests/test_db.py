"""Tests for reading stops from the database."""

import sqlite3

from db import create_table, load_stops
from stops import Stop


def make_test_db() -> sqlite3.Connection:
    """Return an empty database that lives only in memory."""
    connection = sqlite3.connect(":memory:")
    create_table(connection)
    return connection


def test_stops_come_back_in_position_order():
    connection = make_test_db()
    # Inserted out of order on purpose.
    connection.executemany(
        "INSERT INTO stops (position, name, lat, lon) VALUES (?, ?, ?, ?)",
        [(2, "End", 31.0, 35.2), (1, "Start", 32.0, 34.8)],
    )

    stops = load_stops(connection)

    assert stops == [Stop("Start", 32.0, 34.8), Stop("End", 31.0, 35.2)]
