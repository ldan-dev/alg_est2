from heapq import heappush, heappop
import math
from PIL import Image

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
