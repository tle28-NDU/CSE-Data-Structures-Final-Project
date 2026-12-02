from graph import Graph
from minHeap import MinHeap


def dijkstra(graph, start_node, node_times=None):
    "Return shortest distances and predecessors for graph from start_node."
    if start_node not in graph.adj:
        raise ValueError("start node must be present in the graph")

    if node_times is None:
        node_times = {}

    distances = {node: float("inf") for node in graph.adj}
    predecessors = {node: None for node in graph.adj}
    distances[start_node] = 0

    priority_queue = MinHeap()
    priority_queue.insert((0, start_node))

    while len(priority_queue) > 0:
        current_distance, current_node = priority_queue.remove()

        if current_distance > distances[current_node]:
            continue

        for neighbor, edge_weight in graph.get_neighbors(current_node):
            node_time = node_times.get(neighbor, 0)
            candidate_distance = current_distance + edge_weight + node_time

            if candidate_distance < distances[neighbor]:
                distances[neighbor] = candidate_distance
                predecessors[neighbor] = current_node
                priority_queue.insert((candidate_distance, neighbor))

    return distances, predecessors