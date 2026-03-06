from collections import defaultdict

class CriticalLinks:
    def __init__(self, vertices):
        self.V = vertices
        self.graph = defaultdict(list)
        self.time = 0

    def add_edge(self, u, v):
        self.graph[u].append(v)
        self.graph[v].append(u)

    def dfs(self, u, visited, parent, disc, low, bridges):
        visited[u] = True

        disc[u] = self.time
        low[u] = self.time
        self.time += 1

        for v in self.graph[u]:

            if not visited[v]:
                parent[v] = u
                self.dfs(v, visited, parent, disc, low, bridges)

                low[u] = min(low[u], low[v])

                if low[v] > disc[u]:
                    bridges.append((u, v))

            elif v != parent[u]:
                low[u] = min(low[u], disc[v])

    def find_bridges(self):
        visited = [False] * self.V
        disc = [float("inf")] * self.V
        low = [float("inf")] * self.V
        parent = [-1] * self.V
        bridges = []

        for i in range(self.V):
            if not visited[i]:
                self.dfs(i, visited, parent, disc, low, bridges)

        return bridges


g = CriticalLinks(5)

g.add_edge(0,1)
g.add_edge(1,2)
g.add_edge(2,0)
g.add_edge(1,3)
g.add_edge(3,4)

print("Critical Links (Bridges):", g.find_bridges())