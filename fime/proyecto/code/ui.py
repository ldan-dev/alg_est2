"""
LEONARDO DANIEL AVIÑA NERI
Fecha: 06/05/2026 (dd/mm/aaaa)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
Email: ld.avinaneri@ugto.mx

Interfaz grafica configurable para navegacion GPS con grafos.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import csv
import math
import os


class UIConfig:
    """Objeto de configuracion para la interfaz GPS."""
    
    def __init__(self: 'UIConfig') -> None:
        """Inicializa la configuracion con valores por defecto."""
        # Dimensiones de ventana
        self.width = 1280
        self.height = 720
        self.use_custom_size = False
        
        # Archivos
        self.map_file = "map.jpg"
        self.nodes_file = "nodes.csv"
        self.edges_file = "edges.csv"
        
        # Colores
        self.bg_dark = "#2c3e50"
        self.bg_light = "#ecf0f1"
        self.text_white = "white"
        self.text_dark = "#2c3e50"
        self.accent_blue = "#3498db"
        self.accent_green = "#2ecc71"
        self.accent_red = "#e74c3c"
        self.accent_yellow = "#f1c40f"
        self.accent_lime = "#39FF14"
        
        # Elementos de interfaz
        self.panel_width = 280
        self.button_font = ("Arial", 11, "bold")
        self.label_font = ("Arial", 12, "bold")
        self.title_font = ("Arial", 14, "bold")
        
        # Mapa
        self.zoom_level = 1.0
        self.metros_por_pixel = 4.028
        
        # Estilos de puntos
        self.point_radius = 5
        self.point_radius_highlight = 8
        self.line_width = 4
        
    def set_window_size(self: 'UIConfig', width: int, height: int) -> None:
        """Establece las dimensiones de la ventana."""
        self.width = width
        self.height = height
        self.use_custom_size = True
        
    def set_files(self: 'UIConfig', map_file: str, nodes_file: str, edges_file: str) -> None:
        """Establece las rutas de archivos CSV y mapa."""
        self.map_file = map_file
        self.nodes_file = nodes_file
        self.edges_file = edges_file
        
    def set_colors(self: 'UIConfig', **kwargs) -> None:
        """Personaliza los colores. Uso: set_colors(bg_dark='#fff', accent_green='#0f0', ...)"""
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
    
    def set_zoom(self: 'UIConfig', zoom_level: float) -> None:
        """Establece el nivel de zoom (1.0 = normal)."""
        self.zoom_level = max(0.1, zoom_level)
        
    def set_scale(self: 'UIConfig', metros_por_pixel: float) -> None:
        """Establece la escala en metros por pixel. También ajusta el zoom visual."""
        default_scale = 4.028
        self.metros_por_pixel = metros_por_pixel
        self.zoom_level = default_scale / metros_por_pixel


class UIGps:
    """Interfaz grafica de navegacion GPS configurable."""
    
    def __init__(self: 'UIGps', root, config: UIConfig = None, graph=None) -> None:
        """Inicializa la interfaz GPS."""
        self.root = root
        self.config = config if config is not None else UIConfig()
        self.graph = graph
        
        self.root.title("GPS Los Santos - Algoritmos de Grafos")
        self.root.geometry(f"{self.config.width}x{self.config.height}")
        
        # Estructuras de datos
        self.coordenadas = {}
        self.coordenadas_original = {}
        self.grafo = {}
        self.lugares_nombres = []
        self.nombre_a_id = {}
        self.nodes_info = {}
        
        # Componentes UI
        self.canvas = None
        self.img_mapa = None
        self.combo_inicio = None
        self.combo_meta = None
        self.combo_alg = None
        self.lbl_distancia = None
        self.btn_trazar = None
        
        # Estado del canvas
        self.elementos_dibujados = []
    
    def set_graph(self: 'UIGps', graph) -> None:
        """Establece el objeto grafo para busqueda de rutas."""
        self.graph = graph
    
    def scale_coordinates(self: 'UIGps') -> None:
        """Escala todas las coordenadas según el nivel de zoom."""
        for node_id, (x, y) in self.coordenadas_original.items():
            self.coordenadas[node_id] = (int(x * self.config.zoom_level), int(y * self.config.zoom_level))
    
    def load_data(self: 'UIGps') -> None:
        """Carga nodos y aristas desde archivos CSV."""
        base_dir = os.path.dirname(os.path.abspath(self.config.nodes_file))
        if not os.path.isabs(self.config.nodes_file):
            base_dir = os.path.dirname(os.path.abspath(__file__))
        
        try:
            # Cargar nodos
            nodes_path = self.config.nodes_file
            if not os.path.isabs(nodes_path):
                nodes_path = os.path.join(base_dir, nodes_path)
                
            with open(nodes_path, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    node_id = row['id']
                    x, y = int(row['x']), int(row['y'])
                    tipo = row['tipo']
                    nombre = row['nombre']
                    
                    self.coordenadas_original[node_id] = (x, y)
                    self.coordenadas[node_id] = (x, y)
                    self.nodes_info[node_id] = {'tipo': tipo, 'nombre': nombre}
                    
                    if tipo == 'lugar':
                        self.lugares_nombres.append(nombre)
                        self.nombre_a_id[nombre] = node_id
            
            # Cargar aristas
            edges_path = self.config.edges_file
            if not os.path.isabs(edges_path):
                edges_path = os.path.join(base_dir, edges_path)
                
            with open(edges_path, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    n1 = row['node_origen']
                    n2 = row['node_destino']
                    peso = float(row['peso'])
                    
                    if n1 not in self.grafo:
                        self.grafo[n1] = {}
                    if n2 not in self.grafo:
                        self.grafo[n2] = {}
                    
                    self.grafo[n1][n2] = peso
                    self.grafo[n2][n1] = peso
                    
        except FileNotFoundError as e:
            messagebox.showerror("Error", f"No se encontro un archivo: {e}")
            self.root.destroy()
    
    def build_ui(self: 'UIGps') -> None:
        """Construye la interfaz de usuario."""
        # Panel izquierdo (controles)
        panel = tk.Frame(self.root, width=self.config.panel_width, bg=self.config.bg_dark)
        panel.pack(side=tk.LEFT, fill=tk.Y)
        
        tk.Label(
            panel, text="NAVEGADOR", fg=self.config.text_white,
            bg=self.config.bg_dark, font=self.config.title_font
        ).pack(pady=20)
        
        # Punto de partida
        tk.Label(
            panel, text="Punto de Partida (A):", fg=self.config.text_white,
            bg=self.config.bg_dark
        ).pack(pady=5)
        self.combo_inicio = ttk.Combobox(
            panel, values=self.lugares_nombres, state="readonly", width=25
        )
        self.combo_inicio.pack(padx=10)
        
        # Punto de llegada
        tk.Label(
            panel, text="Punto de Llegada (B):", fg=self.config.text_white,
            bg=self.config.bg_dark
        ).pack(pady=5)
        self.combo_meta = ttk.Combobox(
            panel, values=self.lugares_nombres, state="readonly", width=25
        )
        self.combo_meta.pack(padx=10)
        
        # Seleccion de algoritmo
        tk.Label(
            panel, text="Algoritmo:", fg=self.config.text_white,
            bg=self.config.bg_dark
        ).pack(pady=15)
        self.combo_alg = ttk.Combobox(
            panel, values=["Dijkstra", "A* (euclidean)", "A* (manhattan)", "A* (chebyshev)"],
            state="readonly", width=25
        )
        self.combo_alg.current(1)
        self.combo_alg.pack(padx=10)
        
        # Boton trazar ruta
        self.btn_trazar = tk.Button(
            panel, text="Trazar Ruta", command=self.execute_search,
            bg=self.config.accent_green, fg=self.config.text_white,
            font=self.config.button_font
        )
        self.btn_trazar.pack(pady=30, fill=tk.X, padx=20)
        
        # Etiqueta de distancia
        self.lbl_distancia = tk.Label(
            panel, text="Distancia: --", fg=self.config.accent_yellow,
            bg=self.config.bg_dark, font=self.config.label_font
        )
        self.lbl_distancia.pack(pady=10)
        
        # Panel derecho (mapa)
        self.canvas = tk.Canvas(self.root, bg="black", highlightthickness=0)
        self.canvas.pack(side=tk.RIGHT, expand=True, fill=tk.BOTH)
        
        # Cargar imagen del mapa
        try:
            map_path = self.config.map_file
            if not os.path.isabs(map_path):
                base_dir = os.path.dirname(os.path.abspath(__file__))
                map_path = os.path.join(base_dir, map_path)
                
            img_pil = Image.open(map_path)
            
            # Aplicar zoom
            if self.config.zoom_level != 1.0:
                new_width = int(img_pil.width * self.config.zoom_level)
                new_height = int(img_pil.height * self.config.zoom_level)
                img_pil = img_pil.resize((new_width, new_height), Image.Resampling.LANCZOS)
            
            self.img_mapa = ImageTk.PhotoImage(img_pil)
            self.canvas.create_image(0, 0, anchor=tk.NW, image=self.img_mapa)
            
            if not self.config.use_custom_size:
                self.root.geometry(f"{int(img_pil.width + self.config.panel_width)}x{int(img_pil.height)}")
            else:
                self.root.geometry(f"{self.config.width}x{self.config.height}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo cargar la imagen: {e}")
        
        self.scale_coordinates()
        self.draw_initial_places()
    
    def draw_initial_places(self: 'UIGps') -> None:
        """Dibuja todos los puntos de ubicacion inicial en el mapa con sus nombres."""
        for node_id, coords in self.coordenadas.items():
            if self.nodes_info[node_id]['tipo'] == 'lugar':
                x, y = coords
                nombre = self.nodes_info[node_id].get('nombre', 'Sin nombre')
                
                self.canvas.create_oval(
                    x - self.config.point_radius,
                    y - self.config.point_radius,
                    x + self.config.point_radius,
                    y + self.config.point_radius,
                    fill=self.config.accent_blue,
                    outline=self.config.text_white
                )
                
                text_y = y - self.config.point_radius - 12
                
                for offset_x in [-1, 0, 1]:
                    for offset_y in [-1, 0, 1]:
                        if offset_x != 0 or offset_y != 0:
                            self.canvas.create_text(
                                x + offset_x,
                                text_y + offset_y,
                                text=nombre,
                                fill="black",
                                font=("Arial", 10, "bold")
                            )
                
                self.canvas.create_text(
                    x,
                    text_y,
                    text=nombre,
                    fill=self.config.text_white,
                    font=("Arial", 10, "bold")
                )
    
    def execute_search(self: 'UIGps') -> None:
        """Ejecuta el algoritmo de busqueda de rutas."""
        nombre_inicio = self.combo_inicio.get()
        nombre_meta = self.combo_meta.get()
        algoritmo = self.combo_alg.get()
        
        if not nombre_inicio or not nombre_meta:
            messagebox.showwarning("Atencion", "Selecciona un origen y un destino.")
            return
        
        if nombre_inicio == nombre_meta:
            messagebox.showinfo("Aviso", "Ya estas en tu destino.")
            return
        
        # Limpiar ruta anterior
        for elemento in self.elementos_dibujados:
            self.canvas.delete(elemento)
        self.elementos_dibujados.clear()
        
        inicio_id = self.nombre_a_id[nombre_inicio]
        meta_id = self.nombre_a_id[nombre_meta]
        
        # Ejecutar algoritmo
        if self.graph is None:
            messagebox.showerror("Error", "No graph object set.")
            return
        
        # Parsear eleccion de algoritmo
        if algoritmo.startswith("A*"):
            # Extraer tipo de heuristica
            heuristica = "euclidean"
            if "(manhattan)" in algoritmo:
                heuristica = "manhattan"
            elif "(chebyshev)" in algoritmo:
                heuristica = "chebyshev"
            path_optima, costo = self.graph.a_star(inicio_id, meta_id, heuristic=heuristica)
        else:  # Dijkstra
            path_optima, costo = self.graph.dijkstra(inicio_id, meta_id)
        
        if not path_optima:
            messagebox.showerror("Error", "No se encontro un camino entre estos puntos.")
            print("No se encontro ruta entre los puntos seleccionados")
            return
        
        # Dibujar linea de ruta
        for i in range(len(path_optima) - 1):
            x1, y1 = self.coordenadas[path_optima[i]]
            x2, y2 = self.coordenadas[path_optima[i+1]]
            linea = self.canvas.create_line(
                x1, y1, x2, y2,
                fill=self.config.accent_lime,
                width=self.config.line_width,
                capstyle=tk.ROUND
            )
            self.elementos_dibujados.append(linea)
        
        # Resaltar inicio y fin
        xi, yi = self.coordenadas[inicio_id]
        xm, ym = self.coordenadas[meta_id]
        p_inicio = self.canvas.create_oval(
            xi - self.config.point_radius_highlight,
            yi - self.config.point_radius_highlight,
            xi + self.config.point_radius_highlight,
            yi + self.config.point_radius_highlight,
            fill=self.config.accent_green,
            outline=self.config.text_white,
            width=2
        )
        p_meta = self.canvas.create_oval(
            xm - self.config.point_radius_highlight,
            ym - self.config.point_radius_highlight,
            xm + self.config.point_radius_highlight,
            ym + self.config.point_radius_highlight,
            fill=self.config.accent_red,
            outline=self.config.text_white,
            width=2
        )
        self.elementos_dibujados.extend([p_inicio, p_meta])
        
        # Actualizar etiqueta de distancia
        distancia_metros = costo * self.config.metros_por_pixel
        
        if distancia_metros >= 1000:
            self.lbl_distancia.config(text=f"Distancia: {distancia_metros/1000:.2f} km")
        else:
            self.lbl_distancia.config(text=f"Distancia: {int(distancia_metros)} m")
        
        print(f"Ruta encontrada: {path_optima}, Costo: {costo}")
