"""
LEONARDO DANIEL AVIÑA NERI
Fecha: 06/05/2026 (dd/mm/aaaa)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
Email: ld.avinaneri@ugto.mx

DESCRIPTION: Graph implementation with integrated heuristics for A* and Dijkstra
"""

import math
from priority_queue import PriorityQueue


class Graph:
    """
    Graph implementation with adjacency list.
    
    Features:
    - Nodes are arbitrary hashable values
    - Optional per-node data storage (e.g., coordinates)
    - Multiple heuristics for pathfinding algorithms
    - Support for directed and undirected graphs
    
    Heuristics available:
    - "euclidean": Euclidean distance (for 2D coordinates)
    - "manhattan": Manhattan distance (for 2D grid-based coords)
    - "chebyshev": Chebyshev distance (max of coordinate differences)
    """

    def __init__(self, directed: bool = False):
        """
        Initialize graph.
        
        Args:
            directed: If True, edges are directional. Default: False (undirected)
        """
        self.adj = {}
        self.nodes = {}
        self.directed = directed

    # ==================== NODE CRUD ====================
    
    def add_node(self, node, data=None):
        """
        Add a node to the graph.
        
        Args:
            node: Node identifier (must be hashable)
            data: Optional node data (typically coordinates like (x, y))
        """
        if node not in self.adj:
            self.adj[node] = {}
        if data is not None:
            self.nodes[node] = data

    def get_node(self, node):
        """Get node data. Returns None if not present."""
        return self.nodes.get(node)

    def update_node(self, node, data):
        """Update node data. Raises KeyError if node doesn't exist."""
        if node not in self.adj:
            raise KeyError(f"Node {node} does not exist")
        self.nodes[node] = data

    def delete_node(self, node):
        """Remove node and all its incident edges."""
        if node not in self.adj:
            raise KeyError(f"Node {node} does not exist")
        # Remove outgoing edges
        self.adj.pop(node)
        # Remove incoming edges
        for u in list(self.adj.keys()):
            if node in self.adj[u]:
                self.adj[u].pop(node)
        # Remove node data
        self.nodes.pop(node, None)

    # ==================== EDGE CRUD ====================
    
    def add_edge(self, u, v, weight: float = 1.0, bidirectional: bool = None):
        """
        Add edge between nodes.
        
        Args:
            u: Source node
            v: Destination node
            weight: Edge weight (default: 1.0)
            bidirectional: If True, add reverse edge too.
                          If None, uses graph's directed setting.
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

    def get_edge(self, u, v):
        """Get edge weight. Returns None if edge doesn't exist."""
        if u in self.adj and v in self.adj[u]:
            return self.adj[u][v]
        return None

    def delete_edge(self, u, v):
        """Remove edge u->v."""
        if u in self.adj and v in self.adj[u]:
            self.adj[u].pop(v)

    # ==================== HEURISTICS ====================
    
    def _heuristic_euclidean(self, u, v):
        """
        Euclidean distance heuristic for 2D space.
        Suitable for any 2D environment.
        
        Formula: sqrt((x1-x2)^2 + (y1-y2)^2)
        """
        a = self.nodes.get(u)
        b = self.nodes.get(v)
        
        if not isinstance(a, (list, tuple)) or not isinstance(b, (list, tuple)):
            return 0.0
        if len(a) < 2 or len(b) < 2:
            return 0.0
        
        return math.sqrt((a[0] - b[0])**2 + (a[1] - b[1])**2)
    
    def _heuristic_manhattan(self, u, v):
        """
        Manhattan distance heuristic for grid-based movement.
        Suitable for grid worlds where you can only move horizontally/vertically.
        
        Formula: |x1-x2| + |y1-y2|
        """
        a = self.nodes.get(u)
        b = self.nodes.get(v)
        
        if not isinstance(a, (list, tuple)) or not isinstance(b, (list, tuple)):
            return 0.0
        if len(a) < 2 or len(b) < 2:
            return 0.0
        
        return abs(a[0] - b[0]) + abs(a[1] - b[1])
    
    def _heuristic_chebyshev(self, u, v):
        """
        Chebyshev distance heuristic for diagonal movement.
        Suitable for 8-directional movement (like chess king moves).
        
        Formula: max(|x1-x2|, |y1-y2|)
        """
        a = self.nodes.get(u)
        b = self.nodes.get(v)
        
        if not isinstance(a, (list, tuple)) or not isinstance(b, (list, tuple)):
            return 0.0
        if len(a) < 2 or len(b) < 2:
            return 0.0
        
        return max(abs(a[0] - b[0]), abs(a[1] - b[1]))
    
    def _get_heuristic_function(self, heuristic_type):
        """
        Get heuristic function by type name.
        
        Args:
            heuristic_type: String name or callable
                - "euclidean": Euclidean distance (default, best for real maps)
                - "manhattan": Manhattan distance (grid-based)
                - "chebyshev": Chebyshev distance (8-directional)
                - callable: Custom function(u, v) -> float
        
        Returns:
            Callable heuristic function
        """
        if callable(heuristic_type):
            return heuristic_type
        
        heuristic_map = {
            "euclidean": self._heuristic_euclidean,
            "manhattan": self._heuristic_manhattan,
            "chebyshev": self._heuristic_chebyshev,
        }
        
        if heuristic_type in heuristic_map:
            return heuristic_map[heuristic_type]
        
        # Default to Euclidean if unknown
        return self._heuristic_euclidean

    # ==================== PATHFINDING ====================
    
    def dijkstra(self, start, goal):
        """
        Dijkstra's algorithm for shortest path.
        
        Args:
            start: Starting node
            goal: Goal node
        
        Returns:
            Tuple (path_list, total_cost) or ([], inf) if no path exists
        """
        if start not in self.adj or goal not in self.adj:
            return [], float('inf')
        
        dist = {start: 0.0}
        prev = {}
        pq = PriorityQueue()
        pq.push(start, 0.0)
        visited = set()
        
        while not pq.is_empty():
            actual = pq.pop()
            
            if actual in visited:
                continue
            
            visited.add(actual)
            
            if actual == goal:
                break
            
            if actual not in self.adj:
                continue
            
            for v, w in self.adj[actual].items():
                nd = dist[actual] + w
                if nd < dist.get(v, float('inf')):
                    dist[v] = nd
                    prev[v] = actual
                    pq.push(v, nd)
        
        if goal not in dist:
            return [], float('inf')
        
        # Reconstruct path
        path = [goal]
        cur = goal
        while cur != start:
            cur = prev[cur]
            path.append(cur)
        path.reverse()
        
        return path, dist[goal]

    def a_star(self, start, goal, heuristic="euclidean"):
        """
        A* pathfinding algorithm.
        
        Args:
            start: Starting node
            goal: Goal node
            heuristic: Heuristic type ("euclidean", "manhattan", "chebyshev")
                      or custom callable function(u, v) -> float
        
        Returns:
            Tuple (path_list, total_cost) or ([], inf) if no path exists
        """
        if start not in self.adj or goal not in self.adj:
            return [], float('inf')
        
        heuristic_func = self._get_heuristic_function(heuristic)
        
        gscore = {start: 0.0}
        fscore = {start: heuristic_func(start, goal)}
        pq = PriorityQueue()
        pq.push(start, fscore[start])
        came_from = {}
        closed = set()
        
        while not pq.is_empty():
            actual = pq.pop()
            
            if actual == goal:
                # Reconstruct path
                path = [goal]
                cur = goal
                while cur != start:
                    cur = came_from[cur]
                    path.append(cur)
                path.reverse()
                return path, gscore[goal]
            
            if actual in closed:
                continue
            
            closed.add(actual)
            
            if actual not in self.adj:
                continue
            
            for v, w in self.adj[actual].items():
                tentative_g = gscore[actual] + w
                
                if tentative_g < gscore.get(v, float('inf')):
                    came_from[v] = actual
                    gscore[v] = tentative_g
                    f = tentative_g + heuristic_func(v, goal)
                    fscore[v] = f
                    pq.push(v, f)
        
        return [], float('inf')

    # ==================== UTILITIES ====================
    
    def __str__(self):
        """String representation of graph."""
        parts = [f"Directed={self.directed}"]
        for u in sorted(self.adj.keys()):
            parts.append(f"{u} -> {self.adj[u]}")
        return "\n".join(parts)

    def __repr__(self):
        """Representation of graph."""
        return f"Graph(directed={self.directed}, nodes={len(self.adj)}, edges={sum(len(neighbors) for neighbors in self.adj.values()) // (1 if self.directed else 2)})"

