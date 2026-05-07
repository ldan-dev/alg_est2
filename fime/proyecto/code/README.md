# GTA Map Pathfinding (Dijkstra & A*)

Quick setup and run instructions:

- Create a virtualenv and install requirements:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r fime/proyecto/code/requirements.txt
```

- Run the server:

```bash
python -m fime.proyecto.code.server
```

- Open http://127.0.0.1:8000/ in your browser.

Usage:
- Upload your GTA map image using the file chooser and `Upload Map`.
- Click on the map to set Start (green) then End (red).
- Choose algorithm (A* or Dijkstra) and click `Compute Path`.

Notes:
- The server builds a simple grid mask from the uploaded image using brightness thresholding to detect roads. For best results, upload the map image at a reasonable resolution and adjust threshold in `pathfinding.build_grid_from_image` if needed.
