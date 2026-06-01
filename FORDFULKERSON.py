from collections import deque

class Graph:

    def __init__(self, graph):
        self.graph = graph
        self.rows = len(graph)

    def bfs(self, s, t, parent):
        visited = [False] * self.rows
        queue = deque([s])
        visited[s] = True

        while queue:
            u = queue.popleft()

            for v, capacity in enumerate(self.graph[u]):
                if not visited[v] and capacity > 0:
                    queue.append(v)
                    visited[v] = True
                    parent[v] = u

        return visited[t]

    def ford_fulkerson(self, source, sink):

        parent = [-1] * self.rows
        max_flow = 0

        while self.bfs(source, sink, parent):

            path_flow = float("Inf")
            s = sink

            while s != source:
                path_flow = min(
                    path_flow,
                    self.graph[parent[s]][s]
                )
                s = parent[s]

            max_flow += path_flow

            v = sink
            while v != source:
                u = parent[v]
                self.graph[u][v] -= path_flow
                self.graph[v][u] += path_flow
                v = parent[v]

        return max_flow


graph = [
    [0, 20, 15, 0],  # A
    [0, 0, 5, 15],   # B
    [0, 0, 0, 10],   # C
    [0, 0, 0, 0]     # T
]

g = Graph(graph)

source = 0
sink = 3

print("Maximum Patients Transferable:",
      g.ford_fulkerson(source, sink))