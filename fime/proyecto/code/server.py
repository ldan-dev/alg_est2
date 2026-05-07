from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import FileResponse, JSONResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path
import uvicorn
import os
from .pathfinding import build_grid_from_image, dijkstra, astar, build_graph_from_grid
from .graph import Graph
import pickle

HERE = Path(__file__).parent
STATIC_DIR = HERE / "static"
MAP_PATH = STATIC_DIR / "map.png"

# caches built at upload time
GRID_CACHE = None
GRAPH_CACHE = None
GRAPH_NODES = None
SCALE = 1.0

app = FastAPI()
if not STATIC_DIR.exists():
    STATIC_DIR.mkdir(parents=True, exist_ok=True)

app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

@app.get("/", response_class=HTMLResponse)
def index():
    html = (STATIC_DIR / "index.html").read_text(encoding="utf-8") if (STATIC_DIR / "index.html").exists() else "Map UI not found"
    return HTMLResponse(content=html)

@app.post("/api/upload")
async def upload_map(file: UploadFile = File(...)):
    contents = await file.read()
    with open(MAP_PATH, "wb") as f:
        f.write(contents)
    # build grid and graph on upload and cache them for faster queries
    global GRID_CACHE, GRAPH_CACHE, GRAPH_NODES, SCALE
    grid, (W, H), scale = build_grid_from_image(str(MAP_PATH))
    SCALE = scale
    GRID_CACHE = (grid, (W, H))
    # build a reduced graph sampled from grid
    nodes, adj = build_graph_from_grid(grid, step=6, connect_radius=12)
    # convert to Graph instance for path algorithms
    g = Graph(directed=False)
    for nid, (x, y) in nodes.items():
        g.add_node(nid, (x, y))
    for u, nbrs in adj.items():
        for v, w in nbrs.items():
            g.add_edge(u, v, weight=w, bidirectional=True)
    GRAPH_CACHE = g
    GRAPH_NODES = nodes
    return {"ok": True, "message": "Map uploaded"}

@app.post("/api/path")
async def compute_path(start_x: int = Form(...), start_y: int = Form(...), end_x: int = Form(...), end_y: int = Form(...), algorithm: str = Form("astar")):
    if GRAPH_CACHE is None or GRAPH_NODES is None:
        return JSONResponse({"ok": False, "error": "Map not uploaded or graph not built. POST /api/upload first."}, status_code=400)
    # map input pixel coords to graph node ids (find nearest sampled node)
    sx = int(start_x * SCALE)
    sy = int(start_y * SCALE)
    ex = int(end_x * SCALE)
    ey = int(end_y * SCALE)
    def find_nearest_node(px, py):
        best = None
        bestd = float('inf')
        for nid, (x, y) in GRAPH_NODES.items():
            d = (x - px) ** 2 + (y - py) ** 2
            if d < bestd:
                bestd = d
                best = nid
        return best
    start_n = find_nearest_node(sx, sy)
    end_n = find_nearest_node(ex, ey)
    if start_n is None or end_n is None:
        return JSONResponse({"ok": False, "error": "Could not map points to graph nodes."}, status_code=400)
    if algorithm.lower() == "dijkstra":
        path_nodes, cost = GRAPH_CACHE.dijkstra(start_n, end_n)
    else:
        path_nodes, cost = GRAPH_CACHE.a_star(start_n, end_n)
    # convert node ids back to scaled pixel coordinates, then to original image coords
    inv_scale = 1.0 / SCALE
    path_scaled = []
    for nid in path_nodes:
        x, y = GRAPH_NODES[nid]
        path_scaled.append([int(x * inv_scale), int(y * inv_scale)])
    return {"ok": True, "path": path_scaled, "cost": cost}

if __name__ == "__main__":
    uvicorn.run("fime.proyecto.code.server:app", host="127.0.0.1", port=8000, reload=True)
