class Graph:
    def __init__(self):
        self.adj = {}

    def add_vertex(self, u):
        if u not in self.adj:
            self.adj[u] = []

    def add_edge(self, u, v, weight, bidirectional=True):
        self.add_vertex(u)
        self.add_vertex(v)

        self.adj[u].append((v, weight))

        if bidirectional:
            self.adj[v].append((u, weight))

    def get_neighbors(self, u):
        return self.adj.get(u, [])
