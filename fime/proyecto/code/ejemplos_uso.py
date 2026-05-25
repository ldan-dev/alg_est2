"""
EJEMPLO AVANZADO DE USO
Muestra cómo usar los módulos de manera flexible y personalizada
"""

import tkinter as tk
import os
from graph import Graph
from priority_queue import PriorityQueue
from ui import UIGps, UIConfig


# ========== EJEMPLO 1: USO SIMPLE (RECOMENDADO) ==========
def ejemplo_simple():
    """Uso básico con configuración por defecto."""
    from main import main
    main()


# ========== EJEMPLO 2: UI PERSONALIZADA ==========
def ejemplo_ui_personalizada():
    """Crea una UI con colores y dimensiones personalizados."""
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    
    # Crear configuración personalizada
    config = UIConfig()
    config.set_window_size(1600, 900)  # Pantalla más grande
    config.set_files(
        map_file=os.path.join(BASE_DIR, "map.jpg"),
        nodes_file=os.path.join(BASE_DIR, "nodes.csv"),
        edges_file=os.path.join(BASE_DIR, "edges.csv")
    )
    
    # Tema oscuro personalizado
    config.set_colors(
        bg_dark="#0d1117",          # GitHub dark theme
        bg_light="#30363d",
        text_white="#c9d1d9",
        accent_blue="#58a6ff",      # GitHub blue
        accent_green="#3fb950",     # GitHub green
        accent_red="#f85149",       # GitHub red
        accent_yellow="#d29922",
        accent_lime="#85e89d"
    )
    
    # Aplicar zoom y escala
    config.set_zoom(1.0)
    config.set_scale(4.028)
    
    # Crear grafo y UI
    root = tk.Tk()
    graph = Graph(directed=False)
    ui = UIGps(root, config=config, graph=graph)
    
    ui.load_data()
    
    # Poblar grafo con datos cargados
    for node_id, coords in ui.coordenadas.items():
        graph.add_node(node_id, data=coords)
    
    for u in ui.grafo:
        for v, weight in ui.grafo[u].items():
            if not graph.get_edge(v, u):
                graph.add_edge(u, v, weight=weight, bidirectional=False)
    
    ui.build_ui()
    root.mainloop()


# ========== EJEMPLO 3: SOLO GRAFO (SIN UI) ==========
def ejemplo_grafo_standalone():
    """Usa solo el grafo sin interfaz gráfica."""
    import csv
    
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    
    # Crear grafo
    graph = Graph(directed=False)
    
    # Cargar nodos
    with open(os.path.join(BASE_DIR, "nodes.csv"), 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            node_id = row['id']
            x, y = int(row['x']), int(row['y'])
            graph.add_node(node_id, data=(x, y))
    
    # Cargar aristas
    with open(os.path.join(BASE_DIR, "edges.csv"), 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            n1 = row['node_origen']
            n2 = row['node_destino']
            peso = float(row['peso'])
            graph.add_edge(n1, n2, weight=peso)
    
    # Usar el grafo
    print("=" * 60)
    print("COMPARACIÓN DE ALGORITMOS DE BÚSQUEDA")
    print("=" * 60)
    
    # Ejemplo: Buscar ruta entre dos nodos
    start = "node_1"
    goal = "node_10"
    
    # Dijkstra
    path_dij, cost_dij = graph.dijkstra(start, goal)
    print(f"\nDijkstra: {start} -> {goal}")
    print(f"  Camino: {path_dij}")
    print(f"  Costo:  {cost_dij:.2f}")
    
    # A* con diferentes heurísticas
    print(f"\nA* con diferentes heurísticas:")
    
    for heuristic in ["euclidean", "manhattan", "chebyshev"]:
        path, cost = graph.a_star(start, goal, heuristic=heuristic)
        print(f"  {heuristic:12} -> Costo: {cost:.2f}, Nodos: {len(path)}")


# ========== EJEMPLO 4: PRIORITY QUEUE STANDALONE ==========
def ejemplo_priority_queue():
    """Demuestra el uso de la cola de prioridad sin dependencies externas."""
    
    pq = PriorityQueue()
    
    print("\n" + "=" * 60)
    print("PRIORITY QUEUE - OPERACIONES")
    print("=" * 60)
    
    # Agregar elementos
    print("\nAgregando elementos: (prioridad, item)")
    items = [
        (5, "tarea_5"),
        (1, "tarea_1"),
        (3, "tarea_3"),
        (2, "tarea_2"),
        (4, "tarea_4"),
    ]
    
    for priority, item in items:
        pq.push(item, priority)
        print(f"  push({item}, {priority})")
    
    # Ver elemento superior sin extraer
    print(f"\npeek() -> {pq.peek()}")
    print(f"size() -> {pq.size()}")
    
    # Extraer todos los elementos
    print("\nExtrayendo elementos (menor prioridad primero):")
    while not pq.is_empty():
        item = pq.pop()
        print(f"  pop() -> {item}")


# ========== EJEMPLO 5: CALLBACKS Y EVENTOS ==========
def ejemplo_callbacks():
    """Muestra cómo usar callbacks para eventos de UI."""
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    
    config = UIConfig()
    config.set_files(
        map_file=os.path.join(BASE_DIR, "map.jpg"),
        nodes_file=os.path.join(BASE_DIR, "nodes.csv"),
        edges_file=os.path.join(BASE_DIR, "edges.csv")
    )
    
    root = tk.Tk()
    graph = Graph(directed=False)
    ui = UIGps(root, config=config, graph=graph)
    
    ui.load_data()
    for node_id, coords in ui.coordenadas.items():
        graph.add_node(node_id, data=coords)
    for u in ui.grafo:
        for v, weight in ui.grafo[u].items():
            if not graph.get_edge(v, u):
                graph.add_edge(u, v, weight=weight, bidirectional=False)
    
    # Definir callbacks
    def on_ruta_encontrada(path, cost):
        """Se ejecuta cuando se encuentra una ruta."""
        print(f"\n✓ RUTA ENCONTRADA")
        print(f"  Camino: {' -> '.join(path)}")
        print(f"  Costo:  {cost:.2f} pixeles")
        print(f"  Metros: {cost * config.metros_por_pixel:.2f} m")
    
    def on_ruta_no_encontrada():
        """Se ejecuta cuando no hay ruta."""
        print(f"\n✗ NO HAY RUTA")
    
    # Asignar callbacks
    ui.set_on_route_found(on_ruta_encontrada)
    ui.set_on_route_not_found(on_ruta_no_encontrada)
    
    ui.build_ui()
    root.mainloop()


# ========== MAIN ==========
if __name__ == "__main__":
    import sys
    
    print("""
    EJEMPLOS DE USO DISPONIBLES:
    ============================
    1. Uso Simple (default)
    2. UI Personalizada (tema oscuro)
    3. Solo Grafo (sin UI)
    4. Priority Queue (demostración)
    5. Callbacks y Eventos
    
    """)
    
    if len(sys.argv) > 1:
        opcion = sys.argv[1]
    else:
        opcion = input("Selecciona un ejemplo (1-5): ").strip()
    
    ejemplos = {
        "1": ("Uso Simple", ejemplo_simple),
        "2": ("UI Personalizada", ejemplo_ui_personalizada),
        "3": ("Solo Grafo", ejemplo_grafo_standalone),
        "4": ("Priority Queue", ejemplo_priority_queue),
        "5": ("Callbacks", ejemplo_callbacks),
    }
    
    if opcion in ejemplos:
        nombre, func = ejemplos[opcion]
        print(f"\n▶ Ejecutando: {nombre}\n")
        func()
    else:
        print("Opción inválida")
