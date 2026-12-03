#!/usr/bin/env python3

# unit_graph.py: Graph Unit Tests

import unittest

from graph import Graph

# Constants

EDGES = [
    ("Great Court", "Room 4", 3),
    ("Great Court", "Room 18", 5),
    ("Room 4", "Room 6", 2),
    ("Room 6", "Room 18", 4),
]

# Tests

class TestGraph(unittest.TestCase):

    def test_00_graph_create(self):
        graph = Graph()

        self.assertIsNotNone(graph)

    def test_01_graph_add_edge(self):
        graph = Graph()

        graph.add_edge("Great Court", "Room 4", 3)

        self.assertIn(
            ("Room 4", 3),
            graph.get_neighbors("Great Court")
        )

    def test_02_graph_bidirectional(self):
        graph = Graph()

        graph.add_edge("Great Court", "Room 4", 3)

        self.assertIn(
            ("Room 4", 3),
            graph.get_neighbors("Great Court")
        )

        self.assertIn(
            ("Great Court", 3),
            graph.get_neighbors("Room 4")
        )

    def test_03_graph_multiple_edges(self):
        graph = Graph()

        for source, target, weight in EDGES:
            graph.add_edge(source, target, weight)

        for source, target, weight in EDGES:
            self.assertIn(
                (target, weight),
                graph.get_neighbors(source)
            )

            self.assertIn(
                (source, weight),
                graph.get_neighbors(target)
            )

    def test_04_graph_get_neighbors(self):
        graph = Graph()

        for source, target, weight in EDGES:
            graph.add_edge(source, target, weight)

        self.assertCountEqual(
            graph.get_neighbors("Great Court"),
            [
                ("Room 4", 3),
                ("Room 18", 5),
            ]
        )

        self.assertCountEqual(
            graph.get_neighbors("Room 4"),
            [
                ("Great Court", 3),
                ("Room 6", 2),
            ]
        )

        self.assertCountEqual(
            graph.get_neighbors("Room 6"),
            [
                ("Room 4", 2),
                ("Room 18", 4),
            ]
        )

        self.assertCountEqual(
            graph.get_neighbors("Room 18"),
            [
                ("Great Court", 5),
                ("Room 6", 4),
            ]
        )


# Main Execution

if __name__ == "__main__":
    unittest.main()