"""The stops of the road trip, in travel order.

These are example stops. Replace them with the real ones.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Stop:
    """A single stop on the trip."""

    name: str
    lat: float
    lon: float
    description: str = ""


STOPS = [
    Stop("Jerusalem", 31.7767, 35.2345, "Starting point of the trip."),
    Stop("Ein Gedi", 31.4615, 35.3880, "Hike to the waterfalls by the Dead Sea."),
    Stop("Mitzpe Ramon", 30.6099, 34.8013, "Sunset over the Ramon Crater."),
]
