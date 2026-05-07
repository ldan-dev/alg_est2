from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import FileResponse, JSONResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path
import uvicorn
import os
from .pathfinding import build_grid_from_image, dijkstra, astar

HERE = Path(__file__).parent
STATIC_DIR = HERE / "static"
MAP_PATH = STATIC_DIR / "map.png"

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
    return {"ok": True, "message": "Map uploaded"}

@app.post("/api/path")
async def compute_path(start_x: int = Form(...), start_y: int = Form(...), end_x: int = Form(...), end_y: int = Form(...), algorithm: str = Form("astar")):
    if not MAP_PATH.exists():
        return JSONResponse({"ok": False, "error": "Map not uploaded on server (POST /api/upload)."}, status_code=400)
    grid, (W, H), scale = build_grid_from_image(str(MAP_PATH))
    # scale coordinates to internal grid
    sx = int(start_x * scale)
    sy = int(start_y * scale)
    ex = int(end_x * scale)
    ey = int(end_y * scale)
    start = (sx, sy)
    goal = (ex, ey)
    if algorithm.lower() == "dijkstra":
        path = dijkstra(grid, start, goal)
    else:
        path = astar(grid, start, goal)
    # scale back to original image coordinates (approx)
    inv_scale = 1.0 / scale
    path_scaled = [[int(x * inv_scale), int(y * inv_scale)] for (x, y) in path]
    return {"ok": True, "path": path_scaled}

if __name__ == "__main__":
    uvicorn.run("fime.proyecto.code.server:app", host="127.0.0.1", port=8000, reload=True)
