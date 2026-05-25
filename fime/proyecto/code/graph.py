"""
LEONARDO DANIEL AVIÑA NERI
Fecha: 06/05/2026 (dd/mm/aaaa)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
Email: ld.avinaneri@ugto.mx

Grafo con lista de adyacencia y busqueda de rutas con Dijkstra y A*.
Incluye 3 heuristicas integradas para A*.
"""

import math
from priority_queue import PriorityQueue


class Graph:
    """Grafo con soporte para nodos, aristas y busqueda de rutas."""

    def __init__(self: 'Graph', directed: bool = False) -> None:
        """Inicializa el grafo. Si directed=True, las aristas son direccionales."""
        self.adj = {}
        self.nodes = {}
        self.directed = directed
    
    def add_node(self: 'Graph', node, data=None) -> None:
        """Agrega un nodo al grafo. Opcionalmente guarda datos como coordenadas."""
        if node not in self.adj:
            self.adj[node] = {}
        if data is not None:
            self.nodes[node] = data

    def get_node(self: 'Graph', node):
        """Retorna los datos del nodo, o None si no existe."""
        return self.nodes.get(node)

    def update_node(self: 'Graph', node, data) -> None:
        """Actualiza los datos de un nodo existente."""
        if node not in self.adj:
            raise KeyError(f"Nodo {node} no existe")
        self.nodes[node] = data

    def delete_node(self: 'Graph', node: str) -> None:
        """Elimina un nodo y todas sus aristas."""
        if node not in self.adj:
            raise KeyError(f"Nodo {node} no existe")
        # Eliminar aristas salientes
        self.adj.pop(node)
        # Eliminar aristas entrantes
        for u in list(self.adj.keys()):
            if node in self.adj[u]:
                self.adj[u].pop(node)
        # Eliminar datos del nodo
        self.nodes.pop(node, None)
    
    def add_edge(self: 'Graph', u: str, v: str, weight: float = 1.0, bidirectional: bool = None) -> None:
        """Agrega una arista entre dos nodos con peso."""
        if u not in self.adj:
            self.add_node(u)
        if v not in self.adj:
            self.add_node(v)
        
        self.adj[u][v] = float(weight)
        
        if bidirectional is None:
            bidirectional = not self.directed
        
        if bidirectional:
            self.adj[v][u] = float(weight)

    def get_edge(self: 'Graph', u: str, v: str) -> float:
        """Retorna el peso de una arista, o None si no existe."""
        if u in self.adj and v in self.adj[u]:
            return self.adj[u][v]
        return None

    def delete_edge(self: 'Graph', u: str, v: str) -> None:
        """Elimina una arista."""
        if u in self.adj and v in self.adj[u]:
            self.adj[u].pop(v)
    
    def _heuristic_euclidean(self: 'Graph', u: str, v: str) -> float:
        """Distancia euclidiana entre dos puntos en 2D."""
        a = self.nodes.get(u)
        b = self.nodes.get(v)
        
        if not isinstance(a, (list, tuple)) or not isinstance(b, (list, tuple)):
            return 0.0
        if len(a) < 2 or len(b) < 2:
            return 0.0
        
        return math.sqrt((a[0] - b[0])**2 + (a[1] - b[1])**2)
    
    def _heuristic_manhattan(self: 'Graph', u: str, v: str) -> float:
        """Distancia de Manhattan. Ideal para grillas."""
        a = self.nodes.get(u)
        b = self.nodes.get(v)
        
        if not isinstance(a, (list, tuple)) or not isinstance(b, (list, tuple)):
            return 0.0
        if len(a) < 2 or len(b) < 2:
            return 0.0
        
        return abs(a[0] - b[0]) + abs(a[1] - b[1])
    
    def _heuristic_chebyshev(self: 'Graph', u: str, v: str) -> float:
        """Distancia de Chebyshev. Ideal para movimiento 8-direccional."""
        a = self.nodes.get(u)
        b = self.nodes.get(v)
        
        if not isinstance(a, (list, tuple)) or not isinstance(b, (list, tuple)):
            return 0.0
        if len(a) < 2 or len(b) < 2:
            return 0.0
        
        return max(abs(a[0] - b[0]), abs(a[1] - b[1]))
    
    def _get_heuristic_function(self: 'Graph', heuristic_type):
        """Retorna la funcion heuristica solicitada."""
        if callable(heuristic_type):
            return heuristic_type
        
        heuristic_map = {
            "euclidean": self._heuristic_euclidean,
            "manhattan": self._heuristic_manhattan,
            "chebyshev": self._heuristic_chebyshev,
        }
        
        if heuristic_type in heuristic_map:
            return heuristic_map[heuristic_type]
        
        # Por defecto: euclidean
        return self._heuristic_euclidean
    
    def dijkstra(self: 'Graph', start: str, goal: str) -> tuple:
        """Busca la ruta mas corta entre dos nodos usando Dijkstra."""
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
        
        # Reconstruir ruta
        path = [goal]
        cur = goal
        while cur != start:
            cur = prev[cur]
            path.append(cur)
        path.reverse()
        
        return path, dist[goal]

    def a_star(self: 'Graph', start: str, goal: str, heuristic: str = "euclidean") -> tuple:
        """Busca la ruta usando A* con una heuristica especificada."""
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
                # Reconstruir ruta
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
    
    def __str__(self: 'Graph') -> str:
        """Representacion en texto del grafo."""
        parts = [f"Dirigido={self.directed}"]
        for u in sorted(self.adj.keys()):
            parts.append(f"{u} -> {self.adj[u]}")
        return "\n".join(parts)

    def __repr__(self: 'Graph') -> str:
        """Representacion compacta del grafo."""
        return f"Graph(dirigido={self.directed}, nodos={len(self.adj)}, aristas={sum(len(neighbors) for neighbors in self.adj.values()) // (1 if self.directed else 2)})"

