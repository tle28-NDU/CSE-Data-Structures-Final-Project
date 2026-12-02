import random
import time

import matplotlib.pyplot as plt
import networkx as nx

from dijkstra import dijkstra
from graph import Graph


def generate_random_graph(num_nodes, edge_prob=0.3):
    "Create an identical random graph for both implementations."
    custom_graph = Graph()
    networkx_graph = nx.Graph()

    for node in range(num_nodes):
        custom_graph.add_vertex(node)
        networkx_graph.add_node(node)

    for u in range(num_nodes):
        for v in range(u + 1, num_nodes):
            if random.random() < edge_prob:
                weight = random.randint(1, 10)
                custom_graph.add_edge(u, v, weight)
                networkx_graph.add_edge(u, v, weight=weight)

    return custom_graph, networkx_graph


def run_benchmark():
    sizes = [10, 50, 100, 250, 500]
    custom_times = []
    networkx_times = []

    random.seed(42)

    for num_nodes in sizes:
        custom_graph, networkx_graph = generate_random_graph(num_nodes)

        start = time.perf_counter()
        dijkstra(custom_graph, start_node=0)
        custom_times.append(time.perf_counter() - start)

        start = time.perf_counter()
        nx.single_source_dijkstra_path_length(networkx_graph, source=0)
        networkx_times.append(time.perf_counter() - start)

        print(
            f"Nodes: {num_nodes:3d} | "
            f"Custom: {custom_times[-1]:.6f}s | "
            f"NetworkX: {networkx_times[-1]:.6f}s"
        )

    plt.figure(figsize=(8, 5))
    plt.plot(sizes, custom_times, marker="o", label="Custom Dijkstra (MinHeap)")
    plt.plot(sizes, networkx_times, marker="s", label="NetworkX Dijkstra")
    plt.xlabel("Number of Vertices (Nodes)")
    plt.ylabel("Execution Time (seconds)")
    plt.title("Dijkstra Performance Benchmark: Custom vs. NetworkX")
    plt.legend()
    plt.grid(True)
    plt.savefig("dijkstra_benchmark.png")
    print("\nChart saved as 'dijkstra_benchmark.png'")


if __name__ == "__main__":
    run_benchmark()