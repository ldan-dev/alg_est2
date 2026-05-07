"""
LEONARDO DANIEL AVI AVI NERI
Fecha: 06/05/2026  (dd/mm/aaaa)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
Email: ld.avinaneri@ugto.mx
UDA: 
DESCRIPTION: 
"""

from heapq import heappush, heappop
import math

class Graph:
    """Simple graph implementation with adjacency list.

    - Nodes are arbitrary hashable values.
    - `nodes` dict may store optional per-node data (for example coordinates).
    - `adj` is a dict: node -> dict(neighbor -> weight).
    """

    def __init__(self, directed: bool = False):
        self.adj = {}
        self.nodes = {}
        self.directed = directed

    # CRUD para nodes
    def add_node(self, node, data=None):
        """Add a node. If `data` is provided, store it in `nodes`."""
        if node not in self.adj:
            self.adj[node] = {}
        if data is not None:
            self.nodes[node] = data

    def get_node(self, node):
        """Return node data or None if not present."""
        return self.nodes.get(node)

    def update_node(self, node, data):
        """Update node data. Raises KeyError if node missing."""
        if node not in self.adj:
            raise KeyError(f"Node {node} does not exist")
        self.nodes[node] = data

    def delete_node(self, node):
        """Remove node and its incident edges."""
        if node not in self.adj:
            raise KeyError(f"Node {node} does not exist")
        # remove outgoing
        self.adj.pop(node)
        # remove incoming
        for u in list(self.adj.keys()):
            if node in self.adj[u]:
                self.adj[u].pop(node)
        # remove data
        self.nodes.pop(node, None)

    # CRUD para edges
    def add_edge(self, u, v, weight: float = 1.0, bidirectional: bool = None):
        """Add edge u->v with weight. If `bidirectional` is True add v->u.

        If `bidirectional` is None, the graph's `directed` flag is used
        (i.e., bidirectional = not directed).
        """
        if u not in self.adj:
            self.add_node(u)
        if v not in self.adj:
            self.add_node(v)
        self.adj[u][v] = float(weight)
        if bidirectional is None:
            bidirectional = not self.directed
        if bidirectional:
            self.adj[v][u] = float(weight)

    # Pathfinding algorithms
    def dijkstra(self, start, goal):
        """Dijkstra's algorithm. Returns (path_list, total_cost) or ([], inf)."""
        if start not in self.adj or goal not in self.adj:
            return [], float('inf')
        dist = {start: 0.0}
        prev = {}
        pq = [(0.0, start)]
        visited = set()
        while pq:
            d, u = heappop(pq)
            if u in visited:
                continue
            visited.add(u)
            if u == goal:
                break
            for v, w in self.adj[u].items():
                nd = d + w
                if nd < dist.get(v, float('inf')):
                    dist[v] = nd
                    prev[v] = u
                    heappush(pq, (nd, v))
        if goal not in dist:
            return [], float('inf')
        # reconstruct
        path = [goal]
        cur = goal
        while cur != start:
            cur = prev[cur]
            path.append(cur)
        path.reverse()
        return path, dist[goal]

    def a_star(self, start, goal, heuristic=None):
        """A* search. heuristic(u, v) should estimate cost from u to v.

        If no heuristic is provided and nodes store 2D coords as data (x,y),
        Euclidean distance is used. Returns (path_list, total_cost) or ([], inf).
        """
        if start not in self.adj or goal not in self.adj:
            return [], float('inf')
        # default heuristic: Euclidean if coordinates present
        if heuristic is None:
            def heuristic(u, v):
                a = self.nodes.get(u)
                b = self.nodes.get(v)
                if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)) and len(a) >= 2 and len(b) >= 2:
                    return math.hypot(a[0]-b[0], a[1]-b[1])
                return 0.0
        gscore = {start: 0.0}
        fscore = {start: heuristic(start, goal)}
        pq = [(fscore[start], start)]
        came_from = {}
        closed = set()
        while pq:
            f, u = heappop(pq)
            if u == goal:
                # reconstruct
                path = [goal]
                cur = goal
                while cur != start:
                    cur = came_from[cur]
                    path.append(cur)
                path.reverse()
                return path, gscore[goal]
            if u in closed:
                continue
            closed.add(u)
            for v, w in self.adj[u].items():
                tentative_g = gscore[u] + w
                if tentative_g < gscore.get(v, float('inf')):
                    came_from[v] = u
                    gscore[v] = tentative_g
                    f = tentative_g + heuristic(v, goal)
                    heappush(pq, (f, v))
        return [], float('inf')

    def __str__(self):
        parts = [f"Directed={self.directed}"]
        for u in self.adj:
            parts.append(f"{u} -> {self.adj[u]}")
        return "\n".join(parts)


def main():
    """Demo and quick smoke test for the Graph class."""
    g = Graph(directed=False)
    # add nodes with 2D coordinates (for A* heuristic)
    g.add_node('A', (0, 0))
    g.add_node('B', (1, 0))
    g.add_node('C', (1, 1))
    g.add_node('D', (0, 1))
    g.add_edge('A', 'B', 1)
    g.add_edge('B', 'C', 1)
    g.add_edge('C', 'D', 1)
    g.add_edge('A', 'D', 2.5)
    print('Graph:\n', g)
    path_dij, cost_dij = g.dijkstra('A', 'C')
    print('Dijkstra A->C:', path_dij, 'cost=', cost_dij)
    path_astar, cost_astar = g.a_star('A', 'C')
    print('A* A->C:', path_astar, 'cost=', cost_astar)


if __name__ == "__main__":
    main()
