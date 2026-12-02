"""What a single stop on the road trip looks like.

The stops themselves are stored in the database (see db.py).
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Stop:
    """A single stop on the trip."""

    name: str
    lat: float
    lon: float
    description: str = ""
