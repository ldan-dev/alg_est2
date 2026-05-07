from heapq import heappush, heappop
import math
from PIL import Image
from typing import Tuple, Dict

def bresenham_line(x0, y0, x1, y1):
    """Yield integer coordinates on the line from (x0,y0) to (x1,y1)."""
    dx = abs(x1 - x0)
    dy = abs(y1 - y0)
    x, y = x0, y0
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    if dx > dy:
        err = dx // 2
        while x != x1:
            yield x, y
            err -= dy
            if err < 0:
                y += sy
                err += dx
            x += sx
        yield x, y
    else:
        err = dy // 2
        while y != y1:
            yield x, y
            err -= dx
            if err < 0:
                x += sx
                err += dy
            y += sy
        yield x, y

def is_line_passable(grid, a: Tuple[int,int], b: Tuple[int,int]) -> bool:
    """Return True if all pixels on straight line between a and b are passable."""
    for x, y in bresenham_line(a[0], a[1], b[0], b[1]):
        if not grid[y][x]:
            return False
    return True

def build_graph_from_grid(grid, step: int = 6, connect_radius: int = 10):
    """Build a reduced graph from a boolean passable `grid`.

    - `step` controls sampling density (every `step` pixels).
    - `connect_radius` is max pixel distance to attempt connections.

    Returns: (nodes, adj) where nodes: dict[node_id]->(x,y), adj: dict[node_id]->dict(neighbor->weight)
    """
    H = len(grid)
    W = len(grid[0])
    nodes = {}
    node_id = 0
    # sample grid
    samples = []
    for y in range(0, H, step):
        for x in range(0, W, step):
            if grid[y][x]:
                nodes[node_id] = (x, y)
                samples.append(node_id)
                node_id += 1
    adj: Dict[int, Dict[int, float]] = {nid: {} for nid in nodes}
    # connect nearby sampled nodes when line between is passable
    for i in samples:
        xi, yi = nodes[i]
        for j in samples:
            if i == j:
                continue
            xj, yj = nodes[j]
            dx = xj - xi
            dy = yj - yi
            dist = math.hypot(dx, dy)
            if dist <= 0 or dist > connect_radius:
                continue
            # check straight-line passability
            if is_line_passable(grid, (xi, yi), (xj, yj)):
                adj[i][j] = dist
    return nodes, adj

def build_grid_from_image(image_path, max_size=800):
    img = Image.open(image_path).convert("RGB")
    w, h = img.size
    scale = 1.0
    if max(w, h) > max_size:
        scale = max_size / float(max(w, h))
        img = img.resize((int(w * scale), int(h * scale)), Image.LANCZOS)
    pixels = img.load()
    W, H = img.size
    grid = [[True for _ in range(W)] for _ in range(H)]
    # Simple heuristic: roads in GTA map are light gray; mark as passable if brightness high
    for y in range(H):
        for x in range(W):
            r, g, b = pixels[x, y]
            brightness = (r + g + b) / 3
            # treat darker regions (water/landscape) as blocked; adjust threshold if needed
            grid[y][x] = brightness > 80
    return grid, (W, H), scale

def neighbors(pos, W, H, diag=True):
    x, y = pos
    steps = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    if diag:
        steps += [(-1, -1), (-1, 1), (1, -1), (1, 1)]
    for dx, dy in steps:
        nx, ny = x + dx, y + dy
        if 0 <= nx < W and 0 <= ny < H:
            yield (nx, ny)

def heuristic(a, b):
    (x1, y1), (x2, y2) = a, b
    return math.hypot(x2 - x1, y2 - y1)

def reconstruct(came_from, current):
    path = [current]
    while current in came_from:
        current = came_from[current]
        path.append(current)
    path.reverse()
    return path

def dijkstra(grid, start, goal):
    H = len(grid)
    W = len(grid[0])
    sx, sy = start
    gx, gy = goal
    if not grid[sy][sx] or not grid[gy][gx]:
        return []
    dist = {start: 0.0}
    prev = {}
    pq = []
    heappush(pq, (0.0, start))
    while pq:
        d, node = heappop(pq)
        if node == goal:
            return reconstruct(prev, node)
        if d > dist.get(node, float('inf')):
            continue
        for nb in neighbors(node, W, H, diag=True):
            nx, ny = nb
            if not grid[ny][nx]:
                continue
            cost = math.hypot(nb[0] - node[0], nb[1] - node[1])
            nd = d + cost
            if nd < dist.get(nb, float('inf')):
                dist[nb] = nd
                prev[nb] = node
                heappush(pq, (nd, nb))
    return []

def astar(grid, start, goal):
    H = len(grid)
    W = len(grid[0])
    sx, sy = start
    gx, gy = goal
    if not grid[sy][sx] or not grid[gy][gx]:
        return []
    open_set = []
    heappush(open_set, (0 + heuristic(start, goal), 0, start))
    came_from = {}
    gscore = {start: 0}
    while open_set:
        f, g, current = heappop(open_set)
        if current == goal:
            return reconstruct(came_from, current)
        for nb in neighbors(current, W, H, diag=True):
            nx, ny = nb
            if not grid[ny][nx]:
                continue
            tentative_g = gscore[current] + math.hypot(nb[0] - current[0], nb[1] - current[1])
            if tentative_g < gscore.get(nb, float('inf')):
                came_from[nb] = current
                gscore[nb] = tentative_g
                fscore = tentative_g + heuristic(nb, goal)
                heappush(open_set, (fscore, tentative_g, nb))
    return []
