"""Simple graph implementation (no external libraries).

Provides a `Graph` class supporting directed/undirected graphs,
adjacency-list representation, BFS, DFS, Dijkstra (O(n^2) without heap),
topological sort, and cycle detection.
"""

from typing import Dict, Any, List, Tuple, Optional


class Graph:
    def __init__(self, directed: bool = False):
        self._adj: Dict[Any, Dict[Any, float]] = {}
        self.directed = bool(directed)

    def add_node(self, node: Any) -> None:
        if node not in self._adj:
            self._adj[node] = {}

    def add_edge(self, u: Any, v: Any, weight: float = 1.0) -> None:
        self.add_node(u)
        self.add_node(v)
        self._adj[u][v] = weight
        if not self.directed:
            self._adj[v][u] = weight

    def remove_edge(self, u: Any, v: Any) -> None:
        if u in self._adj and v in self._adj[u]:
            del self._adj[u][v]
        if not self.directed and v in self._adj and u in self._adj[v]:
            del self._adj[v][u]

    def remove_node(self, node: Any) -> None:
        if node in self._adj:
            del self._adj[node]
        for nbrs in self._adj.values():
            if node in nbrs:
                del nbrs[node]

    def neighbors(self, node: Any) -> Dict[Any, float]:
        return dict(self._adj.get(node, {}))

    def nodes(self) -> List[Any]:
        return list(self._adj.keys())

    def edges(self) -> List[Tuple[Any, Any, float]]:
        out = []
        for u, nbrs in self._adj.items():
            for v, w in nbrs.items():
                if self.directed or (u <= v):
                    out.append((u, v, w))
        return out

    def has_node(self, node: Any) -> bool:
        return node in self._adj

    def has_edge(self, u: Any, v: Any) -> bool:
        return u in self._adj and v in self._adj[u]

    def bfs(self, start: Any) -> List[Any]:
        if start not in self._adj:
            return []
        visited = set([start])
        order = []
        q = [start]
        while q:
            u = q.pop(0)
            order.append(u)
            for v in self._adj[u].keys():
                if v not in visited:
                    visited.add(v)
                    q.append(v)
        return order

    def dfs(self, start: Any) -> List[Any]:
        if start not in self._adj:
            return []
        visited = set()
        order = []

        def _dfs(u):
            visited.add(u)
            order.append(u)
            for v in self._adj[u].keys():
                if v not in visited:
                    _dfs(v)

        _dfs(start)
        return order

    def dijkstra(self, start: Any) -> Tuple[Dict[Any, float], Dict[Any, Optional[Any]]]:
        # simple O(n^2) implementation to avoid imports
        dist: Dict[Any, float] = {n: float('inf') for n in self._adj}
        prev: Dict[Any, Optional[Any]] = {n: None for n in self._adj}
        if start not in self._adj:
            return dist, prev
        dist[start] = 0.0
        unvisited = set(self._adj.keys())
        while unvisited:
            # pick node with smallest distance
            u = min(unvisited, key=lambda x: dist[x])
            unvisited.remove(u)
            if dist[u] == float('inf'):
                break
            for v, w in self._adj[u].items():
                alt = dist[u] + w
                if alt < dist[v]:
                    dist[v] = alt
                    prev[v] = u
        return dist, prev

    def shortest_path(self, start: Any, goal: Any) -> List[Any]:
        dist, prev = self.dijkstra(start)
        if goal not in prev or dist[goal] == float('inf'):
            return []
        path: List[Any] = []
        cur = goal
        while cur is not None:
            path.append(cur)
            cur = prev[cur]
        path.reverse()
        return path

    def _dfs_cycle_directed(self) -> bool:
        visited = set()
        recstack = set()

        def visit(u):
            visited.add(u)
            recstack.add(u)
            for v in self._adj[u]:
                if v not in visited:
                    if visit(v):
                        return True
                elif v in recstack:
                    return True
            recstack.remove(u)
            return False

        for n in self._adj:
            if n not in visited:
                if visit(n):
                    return True
        return False

    def _dfs_cycle_undirected(self) -> bool:
        visited = set()

        def visit(u, parent):
            visited.add(u)
            for v in self._adj[u]:
                if v == parent:
                    continue
                if v in visited:
                    return True
                if visit(v, u):
                    return True
            return False

        for n in self._adj:
            if n not in visited:
                if visit(n, None):
                    return True
        return False

    def has_cycle(self) -> bool:
        if self.directed:
            return self._dfs_cycle_directed()
        return self._dfs_cycle_undirected()

    def topological_sort(self) -> List[Any]:
        if not self.directed:
            raise ValueError("topological_sort only valid for directed graphs")
        visited = set()
        temp = set()
        order: List[Any] = []

        def visit(u):
            if u in temp:
                raise ValueError("Graph has a cycle")
            if u not in visited:
                temp.add(u)
                for v in self._adj[u]:
                    visit(v)
                temp.remove(u)
                visited.add(u)
                order.append(u)

        for n in self._adj:
            if n not in visited:
                visit(n)
        order.reverse()
        return order

    def __repr__(self) -> str:
        return f"Graph(directed={self.directed}, nodes={len(self._adj)}, edges={len(self.edges())})"


if __name__ == "__main__":
    g = Graph(directed=False)
    g.add_edge('A', 'B')
    g.add_edge('A', 'C')
    g.add_edge('B', 'D')
    g.add_edge('C', 'D')
    g.add_edge('D', 'E')
    print("Graph:", g)
    print("Nodes:", g.nodes())
    print("Edges:", g.edges())
    print("BFS from A:", g.bfs('A'))
    print("DFS from A:", g.dfs('A'))
    print("Has cycle?:", g.has_cycle())

    dg = Graph(directed=True)
    dg.add_edge(1, 2)
    dg.add_edge(2, 3)
    dg.add_edge(3, 4)
    dg.add_edge(1, 4)
    print("\nDirected graph:", dg)
    print("Topo sort:", dg.topological_sort())
    print("Dijkstra from 1:", dg.dijkstra(1)[0])
