import unittest

from dijkstra import dijkstra
from graph import Graph
from minHeap import MinHeap


class TestMuseumPlanner(unittest.TestCase):

    def test_min_heap_ordering(self):
        "Verify MinHeap extracts elements in ascending priority order."
        heap = MinHeap()
        items = [
            (15, "Gallery A"),
            (5, "Gallery B"),
            (20, "Gallery C"),
            (2, "Gallery D"),
        ]

        for item in items:
            heap.insert(item)

        extracted = []
        while len(heap) > 0:
            extracted.append(heap.remove())

        expected = [
            (2, "Gallery D"),
            (5, "Gallery B"),
            (15, "Gallery A"),
            (20, "Gallery C"),
        ]
        self.assertEqual(extracted, expected)

    def test_graph_add_and_neighbors(self):
        "Verify graph correctly adds nodes and bidirectional edges."
        g = Graph()
        g.add_edge("Great Court", "Room 4", 3)

        neighbors = g.get_neighbors("Great Court")
        self.assertIn(("Room 4", 3), neighbors)

        reverse_neighbors = g.get_neighbors("Room 4")
        self.assertIn(("Great Court", 3), reverse_neighbors)

    def test_dijkstra_with_node_times(self):
        "Verify Dijkstra calculates path distances with transit and node times."
        g = Graph()

        # Path 1: Direct connection A -> C (walk time = 10)
        g.add_edge("A", "C", 10)

        # Path 2: Connection A -> B -> C (walk times: A->B=2, B->C=3)
        g.add_edge("A", "B", 2)
        g.add_edge("B", "C", 3)

        # Dwell/congestion times at nodes
        node_times = {"A": 0, "B": 1, "C": 5}
        distances, predecessors = dijkstra(g, "A", node_times=node_times)

        # Path A -> B -> C:
        # (2 + node_time(B)=1) + (3 + node_time(C)=5) = 11 total cost
        # Direct A -> C: (10 + node_time(C)=5) = 15 total cost
        self.assertEqual(distances["C"], 11)
        self.assertEqual(predecessors["C"], "B")


if __name__ == "__main__":
    unittest.main()