"""
LEONARDO DANIEL AVIÑA NERI
Fecha: 06/05/2026 (dd/mm/aaaa)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
Email: ld.avinaneri@ugto.mx

Aplicacion principal de navegacion GPS.
Punto de entrada del sistema de navegacion con grafos y busqueda de rutas.
"""

import tkinter as tk
import os
from graph import Graph
from ui import UIGps, UIConfig


def main() -> None:
    """Punto de entrada de la aplicacion GPS."""
    
    # Directorio base para las rutas de archivos
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    
    config = UIConfig()
    
    config.set_files(
        map_file=os.path.join(BASE_DIR, "map.jpg"),
        nodes_file=os.path.join(BASE_DIR, "nodes.csv"),
        edges_file=os.path.join(BASE_DIR, "edges.csv")
    )
    
    config.set_colors(
        bg_dark="#2c3e50",
        accent_blue="#3498db",
        accent_green="#2ecc71",
        accent_red="#e74c3c",
        accent_yellow="#f1c40f",
        accent_lime="#39FF14"
    )
    
    config.set_window_size(1380, 720)
    
    config.set_scale(4.028)
    
    graph = Graph(directed=False)
    
    # crear interfaz
    root = tk.Tk()
    ui = UIGps(root, config=config, graph=graph)
    
    ui.load_data() # cargar csv
    
    # poblar el grafo con los datos cargados
    for node_id, coords in ui.coordenadas.items():
        graph.add_node(node_id, data=coords)
    
    # Agregar aristas - evitar duplicados
    seen_edges = set()
    for u in ui.grafo:
        for v, weight in ui.grafo[u].items():
            # Representacion canonica de arista para evitar duplicados
            edge_key = tuple(sorted([u, v]))
            if edge_key not in seen_edges:
                graph.add_edge(u, v, weight=weight, bidirectional=True)
                seen_edges.add(edge_key)
    
    ui.build_ui()
    
    root.mainloop()


if __name__ == "__main__":
    main()