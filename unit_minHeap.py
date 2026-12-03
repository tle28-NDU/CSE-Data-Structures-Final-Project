#!/usr/bin/env python3

# unit_minHeap.py: MinHeap Unit Tests

import unittest

from minHeap import MinHeap

# Constants

ITEMS = [
    (15, "Gallery A"),
    (5, "Gallery B"),
    (20, "Gallery C"),
    (2, "Gallery D"),
]

EXPECTED = [
    (2, "Gallery D"),
    (5, "Gallery B"),
    (15, "Gallery A"),
    (20, "Gallery C"),
]

# Tests

class TestMinHeap(unittest.TestCase):

    def test_00_min_heap_create(self):
        heap = MinHeap()

        self.assertIsNotNone(heap)
        self.assertEqual(len(heap), 0)

    def test_01_min_heap_insert(self):
        heap = MinHeap()

        heap.insert(ITEMS[0])
        self.assertEqual(len(heap), 1)

        heap.insert(ITEMS[1])
        self.assertEqual(len(heap), 2)

        heap.insert(ITEMS[2])
        self.assertEqual(len(heap), 3)

        heap.insert(ITEMS[3])
        self.assertEqual(len(heap), 4)

    def test_02_min_heap_remove(self):
        heap = MinHeap()

        for item in ITEMS:
            heap.insert(item)

        self.assertEqual(heap.remove(), EXPECTED[0])
        self.assertEqual(len(heap), 3)

        self.assertEqual(heap.remove(), EXPECTED[1])
        self.assertEqual(len(heap), 2)

        self.assertEqual(heap.remove(), EXPECTED[2])
        self.assertEqual(len(heap), 1)

        self.assertEqual(heap.remove(), EXPECTED[3])
        self.assertEqual(len(heap), 0)

    def test_03_min_heap_len(self):
        heap = MinHeap()

        self.assertEqual(len(heap), 0)

        for index, item in enumerate(ITEMS):
            heap.insert(item)
            self.assertEqual(len(heap), index + 1)

        for size in range(len(ITEMS) - 1, -1, -1):
            heap.remove()
            self.assertEqual(len(heap), size)

    def test_04_min_heap_ordering(self):
        heap = MinHeap()

        for item in ITEMS:
            heap.insert(item)

        extracted = []

        while len(heap) > 0:
            extracted.append(heap.remove())

        self.assertEqual(extracted, EXPECTED)

    def test_05_min_heap_single_element(self):
        heap = MinHeap()

        heap.insert((5, "Gallery A"))

        self.assertEqual(len(heap), 1)
        self.assertEqual(heap.remove(), (5, "Gallery A"))
        self.assertEqual(len(heap), 0)

    def test_06_min_heap_duplicate_elements(self):
        heap = MinHeap()

        heap.insert((5, "Gallery A"))
        heap.insert((5, "Gallery A"))
        heap.insert((2, "Gallery B"))

        self.assertEqual(heap.remove(), (2, "Gallery B"))
        self.assertEqual(heap.remove(), (5, "Gallery A"))
        self.assertEqual(heap.remove(), (5, "Gallery A"))
        self.assertEqual(len(heap), 0)


# Main Execution

if __name__ == "__main__":
    unittest.main()