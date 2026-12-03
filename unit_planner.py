#!/usr/bin/env python3

# unit_planner.py: Museum Planner Unit Tests

import unittest

from graph import Graph
from planner import plan_tour

# Constants

ROOMS = {
    "start": {
        "name": "Entrance",
        "rating": 1,
    },
    "near": {
        "name": "Nearby Gallery",
        "rating": 5,
    },
    "far": {
        "name": "Distant Gallery",
        "rating": 2,
    },
}

EFFECTIVE_TIMES = {
    "start": 0,
    "near": 2,
    "far": 1,
}

EDGES = [
    ("start", "near", 1),
    ("start", "far", 10),
    ("near", "far", 2),
]

# Tests

class TestPlanner(unittest.TestCase):

    def test_00_plan_tour(self):
        graph = Graph()

        for source, target, weight in EDGES:
            graph.add_edge(source, target, weight)

        itinerary, total_time = plan_tour(
            graph,
            ROOMS,
            EFFECTIVE_TIMES,
            time_budget=8,
            start_room="start"
        )

        visited_rooms = [
            step["room"]
            for step in itinerary
            if step["type"] == "visit"
        ]

        self.assertEqual(
            visited_rooms,
            ["start", "near", "far"]
        )

        self.assertEqual(total_time, 6)

    def test_01_plan_tour_must_see(self):
        graph = Graph()

        graph.add_edge("start", "must_see", 2)
        graph.add_edge("start", "optional", 1)
        graph.add_edge("must_see", "optional", 1)

        rooms = {
            "start": {
                "name": "Entrance",
                "rating": 1,
            },
            "must_see": {
                "name": "Must-see Gallery",
                "rating": 1,
            },
            "optional": {
                "name": "Popular Gallery",
                "rating": 100,
            },
        }

        effective_times = {
            "start": 1,
            "must_see": 2,
            "optional": 2,
        }

        itinerary, total_time = plan_tour(
            graph,
            rooms,
            effective_times,
            time_budget=8,
            must_see_list=["must_see"],
            start_room="start"
        )

        visited_rooms = [
            step["room"]
            for step in itinerary
            if step["type"] == "visit"
        ]

        self.assertEqual(
            visited_rooms,
            ["start", "must_see", "optional"]
        )

        self.assertEqual(total_time, 8)

    def test_02_plan_tour_duplicate_must_see(self):
        graph = Graph()

        for source, target, weight in EDGES:
            graph.add_edge(source, target, weight)

        itinerary, total_time = plan_tour(
            graph,
            ROOMS,
            EFFECTIVE_TIMES,
            time_budget=8,
            must_see_list=["near", "near", "unknown"],
            start_room="start"
        )

        visited_rooms = [
            step["room"]
            for step in itinerary
            if step["type"] == "visit"
        ]

        self.assertEqual(visited_rooms.count("near"), 1)
        self.assertNotIn("unknown", visited_rooms)
        self.assertEqual(total_time, 6)

    def test_03_plan_tour_transit_time(self):
        graph = Graph()

        for source, target, weight in EDGES:
            graph.add_edge(source, target, weight)

        itinerary, total_time = plan_tour(
            graph,
            ROOMS,
            EFFECTIVE_TIMES,
            time_budget=8,
            start_room="start"
        )

        walk_steps = [
            step for step in itinerary
            if step["type"] == "walk"
        ]

        self.assertEqual(len(walk_steps), 2)
        self.assertEqual(walk_steps[0]["transit_time"], 1)
        self.assertEqual(walk_steps[1]["transit_time"], 2)
        self.assertEqual(total_time, 6)

    def test_04_plan_tour_time_budget(self):
        graph = Graph()

        for source, target, weight in EDGES:
            graph.add_edge(source, target, weight)

        itinerary, total_time = plan_tour(
            graph,
            ROOMS,
            EFFECTIVE_TIMES,
            time_budget=3,
            start_room="start"
        )

        visited_rooms = [
            step["room"]
            for step in itinerary
            if step["type"] == "visit"
        ]

        self.assertEqual(
            visited_rooms,
            ["start", "near"]
        )

        self.assertEqual(total_time, 3)

    def test_05_plan_tour_insufficient_time(self):
        graph = Graph()

        for source, target, weight in EDGES:
            graph.add_edge(source, target, weight)

        itinerary, total_time = plan_tour(
            graph,
            ROOMS,
            EFFECTIVE_TIMES,
            time_budget=1,
            start_room="start"
        )

        visited_rooms = [
            step["room"]
            for step in itinerary
            if step["type"] == "visit"
        ]

        self.assertEqual(visited_rooms, ["start"])
        self.assertEqual(total_time, 0)

    def test_06_plan_tour_disconnected(self):
        graph = Graph()

        graph.add_edge("start", "near", 1)
        graph.add_edge("far", "other", 2)

        rooms = {
            "start": {"name": "Entrance", "rating": 1},
            "near": {"name": "Nearby Gallery", "rating": 5},
            "far": {"name": "Distant Gallery", "rating": 5},
            "other": {"name": "Other Gallery", "rating": 5},
        }

        effective_times = {
            "start": 0,
            "near": 2,
            "far": 1,
            "other": 1,
        }

        itinerary, total_time = plan_tour(
            graph,
            rooms,
            effective_times,
            time_budget=20,
            start_room="start"
        )

        visited_rooms = [
            step["room"]
            for step in itinerary
            if step["type"] == "visit"
        ]

        self.assertEqual(
            visited_rooms,
            ["start", "near"]
        )

        self.assertEqual(total_time, 3)

    def test_07_plan_tour_exact_budget(self):
        graph = Graph()

        for source, target, weight in EDGES:
            graph.add_edge(source, target, weight)

        itinerary, total_time = plan_tour(
            graph,
            ROOMS,
            EFFECTIVE_TIMES,
            time_budget=6,
            start_room="start"
        )

        visited_rooms = [
            step["room"]
            for step in itinerary
            if step["type"] == "visit"
        ]

        self.assertEqual(
            visited_rooms,
            ["start", "near", "far"]
        )

        self.assertEqual(total_time, 6)


# Main Execution

if __name__ == "__main__":
    unittest.main()