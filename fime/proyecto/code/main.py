"""
LEONARDO DANIEL AVIÑA NERI
Fecha: 06/05/2026 (dd/mm/aaaa)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
Email: ld.avinaneri@ugto.mx

DESCRIPTION: Main GPS Navigation Application
Entry point for the GPS navigation system using graphs with pathfinding.
"""

import tkinter as tk
import os
from graph import Graph
from ui import UIGps, UIConfig


def main():
    """Main entry point for the GPS application."""
    
    # Get the base directory for file paths
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    
    # ==================== CONFIGURE UI ====================
    config = UIConfig()
    
    # Set file paths
    config.set_files(
        map_file=os.path.join(BASE_DIR, "map.jpg"),
        nodes_file=os.path.join(BASE_DIR, "nodes.csv"),
        edges_file=os.path.join(BASE_DIR, "edges.csv")
    )
    
    # Customize colors (optional)
    config.set_colors(
        bg_dark="#2c3e50",
        accent_blue="#3498db",
        accent_green="#2ecc71",
        accent_red="#e74c3c",
        accent_yellow="#f1c40f",
        accent_lime="#39FF14"
    )
    
    # Set window size
    config.set_window_size(1280, 720)
    
    # Set scale (meters per pixel)
    config.set_scale(4.028)
    
    # ==================== CREATE GRAPH ====================
    graph = Graph(directed=False)
    
    # ==================== CREATE UI ====================
    root = tk.Tk()
    ui = UIGps(root, config=config, graph=graph)
    
    # Load data from CSV files
    ui.load_data()
    
    # Populate graph with loaded data
    for node_id, coords in ui.coordenadas.items():
        graph.add_node(node_id, data=coords)
    
    # Add edges - track seen edges to avoid duplicates
    seen_edges = set()
    for u in ui.grafo:
        for v, weight in ui.grafo[u].items():
            # Create canonical edge representation to avoid duplicates
            edge_key = tuple(sorted([u, v]))
            if edge_key not in seen_edges:
                graph.add_edge(u, v, weight=weight, bidirectional=True)
                seen_edges.add(edge_key)
    
    # Build the interface
    ui.build_ui()
    
    # Optional: Set callbacks for route events
    def on_route_found(path, cost):
        """Called when a route is successfully found."""
        print(f"Route found: {path}, Cost: {cost}")
    
    def on_route_not_found():
        """Called when no route is found."""
        print("No route found between selected points")
    
    ui.set_on_route_found(on_route_found)
    ui.set_on_route_not_found(on_route_not_found)
    
    # Start the application
    root.mainloop()


if __name__ == "__main__":
    main()