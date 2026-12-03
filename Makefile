# Museum Optimizer Makefile

PYTHON = py

# Unit Tests

test:
	$(PYTHON) -m unittest discover -p "unit_*.py" -v

test-minheap:
	$(PYTHON) -m unittest unit_minHeap -v

test-graph:
	$(PYTHON) -m unittest unit_graph -v

test-dijkstra:
	$(PYTHON) -m unittest unit_dijkstra -v

test-planner:
	$(PYTHON) -m unittest unit_planner -v

# Benchmark

benchmark:
	$(PYTHON) benchmark.py

# Cleanup

clean:
	rm -rf __pycache__

.PHONY: test test-minheap test-graph test-dijkstra \
        test-planner benchmark clean