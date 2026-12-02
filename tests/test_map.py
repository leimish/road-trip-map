"""Tests for building the road trip map."""

import dataclasses

import folium
import pytest

from main import build_map
from stops import Stop

# Test data, kept separate from the real stops in the database so the tests don't break
# when the trip's stops change.
TEST_STOPS = [
    Stop("Start", 32.0, 34.8, "First stop"),
    Stop("End", 31.0, 35.2, "Last stop"),
]


def children_of_type(trip_map: folium.Map, layer_type: type) -> list:
    """Return the layers of the given type that were added to the map."""
    return [child for child in trip_map._children.values() if isinstance(child, layer_type)]


def test_one_marker_per_stop():
    trip_map = build_map(TEST_STOPS)

    markers = children_of_type(trip_map, folium.Marker)

    assert len(markers) == len(TEST_STOPS)


def test_markers_follow_stop_order():
    trip_map = build_map(TEST_STOPS)

    markers = children_of_type(trip_map, folium.Marker)

    assert [list(marker.location) for marker in markers] == [
        [stop.lat, stop.lon] for stop in TEST_STOPS
    ]


def test_route_line_connects_stops_in_order():
    trip_map = build_map(TEST_STOPS)

    lines = children_of_type(trip_map, folium.PolyLine)

    assert len(lines) == 1
    assert [list(point) for point in lines[0].locations] == [
        [stop.lat, stop.lon] for stop in TEST_STOPS
    ]


def test_stop_is_immutable():
    stop = Stop("Start", 32.0, 34.8)

    with pytest.raises(dataclasses.FrozenInstanceError):
        stop.lat = 0.0
