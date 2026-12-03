#!/usr/bin/env python3

# unit_dijkstra.py: Dijkstra Unit Tests

import unittest

from graph import Graph
from dijkstra import dijkstra

# Constants

EDGES = [
    ("A", "B", 2),
    ("B", "C", 3),
    ("A", "C", 10),
    ("C", "D", 4),
    ("B", "D", 12),
]

# Tests

class TestDijkstra(unittest.TestCase):

    def test_00_dijkstra_direct_path(self):
        graph = Graph()

        graph.add_edge("A", "B", 5)

        distances, predecessors = dijkstra(graph, "A")

        self.assertEqual(distances["A"], 0)
        self.assertEqual(distances["B"], 5)
        self.assertEqual(predecessors["B"], "A")

    def test_01_dijkstra_shortest_path(self):
        graph = Graph()

        for source, target, weight in EDGES:
            graph.add_edge(source, target, weight)

        distances, predecessors = dijkstra(graph, "A")

        self.assertEqual(distances["A"], 0)
        self.assertEqual(distances["B"], 2)
        self.assertEqual(distances["C"], 5)
        self.assertEqual(distances["D"], 9)

    def test_02_dijkstra_predecessors(self):
        graph = Graph()

        for source, target, weight in EDGES:
            graph.add_edge(source, target, weight)

        distances, predecessors = dijkstra(graph, "A")

        self.assertEqual(predecessors["B"], "A")
        self.assertEqual(predecessors["C"], "B")
        self.assertEqual(predecessors["D"], "C")

    def test_03_dijkstra_node_times(self):
        graph = Graph()

        graph.add_edge("A", "C", 10)
        graph.add_edge("A", "B", 2)
        graph.add_edge("B", "C", 3)

        node_times = {
            "A": 0,
            "B": 1,
            "C": 5,
        }

        distances, predecessors = dijkstra(
            graph,
            "A",
            node_times=node_times
        )

        self.assertEqual(distances["A"], 0)
        self.assertEqual(distances["B"], 3)
        self.assertEqual(distances["C"], 11)

        self.assertEqual(predecessors["B"], "A")
        self.assertEqual(predecessors["C"], "B")

    def test_04_dijkstra_disconnected(self):
        graph = Graph()

        graph.add_edge("A", "B", 2)
        graph.add_edge("C", "D", 3)

        distances, predecessors = dijkstra(graph, "A")

        self.assertEqual(distances["A"], 0)
        self.assertEqual(distances["B"], 2)

        self.assertEqual(
            distances.get("C", float("inf")),
            float("inf")
        )

        self.assertEqual(
            distances.get("D", float("inf")),
            float("inf")
        )

    def test_05_dijkstra_reverse_path(self):
        graph = Graph()

        for source, target, weight in EDGES:
            graph.add_edge(source, target, weight)

        distances, predecessors = dijkstra(graph, "D")

        self.assertEqual(distances["D"], 0)
        self.assertEqual(distances["C"], 4)
        self.assertEqual(distances["B"], 7)
        self.assertEqual(distances["A"], 9)

    def test_06_dijkstra_zero_node_times(self):
        graph = Graph()

        for source, target, weight in EDGES:
            graph.add_edge(source, target, weight)

        node_times = {
            "A": 0,
            "B": 0,
            "C": 0,
            "D": 0,
        }

        distances, predecessors = dijkstra(
            graph,
            "A",
            node_times=node_times
        )

        self.assertEqual(distances["A"], 0)
        self.assertEqual(distances["B"], 2)
        self.assertEqual(distances["C"], 5)
        self.assertEqual(distances["D"], 9)


# Main Execution

if __name__ == "__main__":
    unittest.main()