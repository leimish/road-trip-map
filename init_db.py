"""Create the database and fill it with the initial stops. Run once."""

import sqlite3

from db import DB_FILE, create_table

# (position, name, lat, lon, description)
INITIAL_STOPS = [
    (1, "Jerusalem", 31.7767, 35.2345, "Starting point of the trip."),
    (2, "Ein Gedi", 31.4615, 35.3880, "Hike to the waterfalls by the Dead Sea."),
    (3, "Mitzpe Ramon", 30.6099, 34.8013, "Sunset over the Ramon Crater."),
]


def main() -> None:
    connection = sqlite3.connect(DB_FILE)
    # The "with" block commits if everything succeeds, or rolls back on error.
    with connection:
        create_table(connection)
        connection.executemany(
            "INSERT INTO stops (position, name, lat, lon, description) VALUES (?, ?, ?, ?, ?)",
            INITIAL_STOPS,
        )
    connection.close()
    print(f"Database created at {DB_FILE}")


if __name__ == "__main__":
    main()
