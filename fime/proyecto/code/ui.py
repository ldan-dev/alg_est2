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
    
    def __init__(self) -> None:
        """Inicializa la configuracion con valores por defecto."""

        self.width = 1280
        self.height = 720
        self.use_custom_size = False
        
        self.map_file = "map.jpg"
        self.nodes_file = "nodes.csv"
        self.edges_file = "edges.csv"
        
        self.bg_dark = "#2c3e50"
        self.bg_light = "#ecf0f1"
        self.text_white = "white"
        self.text_dark = "#2c3e50"
        self.accent_blue = "#3498db"
        self.accent_green = "#2ecc71"
        self.accent_red = "#e74c3c"
        self.accent_yellow = "#f1c40f"
        self.accent_lime = "#39FF14"
        
        # elementos de interfaz
        self.panel_width = 280
        self.button_font = ("Arial", 11, "bold")
        self.label_font = ("Arial", 12, "bold")
        self.title_font = ("Arial", 14, "bold")
        
        # para el mapa
        self.zoom_level = 1.0
        self.metros_px = 4.028
        
        # puntos
        self.point_radius = 5
        self.point_radius_highlight = 8
        self.line_width = 4
        
    def set_window_size(self, width: int, height: int) -> None:
        """Establece las dimensiones de la ventana"""
        self.width = width
        self.height = height
        self.use_custom_size = True
        
    def set_files(self, map_file: str, nodes_file: str, edges_file: str) -> None:
        """Establece las rutas de archivos CSV y mapa"""
        self.map_file = map_file
        self.nodes_file = nodes_file
        self.edges_file = edges_file
        
    def set_colors(self, **kwargs) -> None:
        """Personalizar los colores"""
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
    
    def set_zoom(self, zoom_level: float) -> None:
        """Establece el nivel de zoom (1.0 = normal)"""
        self.zoom_level = max(0.1, zoom_level)
        
    def set_scale(self, metros_px: float) -> None:
        """Establece la "escala" en metros por pixel. También ajusta el zoom visual."""
        default_scale = 4.028
        self.metros_px = metros_px
        self.zoom_level = default_scale / metros_px


class UIGps:
    """Interfaz grafica de navegacion GPS configurable."""
    
    # km/h
    VELOCIDADES_MAXIMAS = {
        "A pie": 5,              
        "Bicicleta": 20,         
        "Auto": 80,              
        "Pegassi Tezeract": 200,
    }
    
    def __init__(self, root, config: UIConfig = None, graph=None) -> None:
        self.root = root  # Ventana principal tkinter
        self.config = config if config is not None else UIConfig()  # Configuracion de UI
        self.graph = graph  # Objeto grafo para pathfinding
        
        self.root.title("GPS Los Santos - Leonardo Daniel Aviña Neri")
        self.root.geometry(f"{self.config.width}x{self.config.height}")
        
        self.coordenadas = {}  # escaladas
        self.coordenadas_original = {}
        self.grafo = {}  # Adjacency list del grafo
        self.lugares_nombres = []
        self.nombre_a_id = {}  # mapeo nombre -> id nodo
        self.nodes_info = {}  # (tipo, nombre)
        
        # Componentes UI
        self.canvas = None  
        self.img_mapa = None

        # Combobox
        self.combo_inicio = None  # A
        self.combo_meta = None  # B
        self.combo_alg = None  # sel. algoritmo
        self.combo_vehiculo = None  # sel. vehiculo
        self.spin_velocidad = None
        self.lbl_velocidad_maxima = None
        self.lbl_distancia = None
        self.btn_trazar = None
        
        # estado del canvas
        self.elementos_dibujados = []
    
    def set_graph(self, graph) -> None:
        """Establecer el objeto grafo para busqueda de rutas"""
        self.graph = graph
    
    def _on_vehiculo_changed(self, event=None) -> None:
        """Actualizar velocidad maxima cuando cambia el vehiculo."""
        vehiculo = self.combo_vehiculo.get()
        velocidad_max = self.VELOCIDADES_MAXIMAS.get(vehiculo, 5)
        
        self.spin_velocidad.config(to=velocidad_max)
        self.spin_velocidad.delete(0, tk.END)
        self.spin_velocidad.insert(0, str(velocidad_max))
        
        self.lbl_velocidad_maxima.config(text=f"Max: {velocidad_max} km/h")
    
    def scale_coordinates(self) -> None:
        """Escalar todas las coordenadas según el nivel de zoom"""
        for node_id, (x, y) in self.coordenadas_original.items():
            self.coordenadas[node_id] = (int(x * self.config.zoom_level), int(y * self.config.zoom_level))
    
    def load_data(self) -> None:
        """Carga nodos y aristas desde archivos CSV"""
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
                    
                    # para mostrar los nombres en la ui
                    if tipo == 'lugar':
                        self.lugares_nombres.append(nombre)
                        self.nombre_a_id[nombre] = node_id
            
            # cargar aristas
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
            messagebox.showerror("ERROR", f"No se encontro un archivo: {e}")
            self.root.destroy()
    
    def build_ui(self) -> None:
        """construye la UI"""
        # Panel izquierdo para controles
        panel = tk.Frame(self.root, width=self.config.panel_width, bg=self.config.bg_dark)
        panel.pack(side=tk.LEFT, fill=tk.Y)
        
        tk.Label(
            panel, text="NAVEGADOR", fg=self.config.text_white,
            bg=self.config.bg_dark, font=self.config.title_font
        ).pack(pady=20)
        
        # punto de partida
        tk.Label(
            panel, text="Punto de Partida (A):", fg=self.config.text_white,
            bg=self.config.bg_dark
        ).pack(pady=5)
        self.combo_inicio = ttk.Combobox(
            panel, values=self.lugares_nombres, state="readonly", width=25
        )
        self.combo_inicio.pack(padx=10)
        
        # punto de llegada
        tk.Label(
            panel, text="Punto de Llegada (B):", fg=self.config.text_white,
            bg=self.config.bg_dark
        ).pack(pady=5)
        self.combo_meta = ttk.Combobox(
            panel, values=self.lugares_nombres, state="readonly", width=25
        )
        self.combo_meta.pack(padx=10)
        
        # seleccion de algoritmo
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
        
        # selector de vehiculo
        tk.Label(
            panel, text="Vehículo:", fg=self.config.text_white,
            bg=self.config.bg_dark
        ).pack(pady=15)
        self.combo_vehiculo = ttk.Combobox(
            panel, values=list(self.VELOCIDADES_MAXIMAS.keys()),
            state="readonly", width=25
        )
        self.combo_vehiculo.current(0)
        self.combo_vehiculo.pack(padx=10)
        self.combo_vehiculo.bind("<<ComboboxSelected>>", self._on_vehiculo_changed)
        
        # selector de velocidad
        tk.Label(
            panel, text="Velocidad (km/h):", fg=self.config.text_white,
            bg=self.config.bg_dark
        ).pack(pady=10)
        
        frame_velocidad = tk.Frame(panel, bg=self.config.bg_dark)
        frame_velocidad.pack(padx=10, fill=tk.X)
        
        self.spin_velocidad = tk.Spinbox(
            frame_velocidad, from_=1, to=200, width=10,
            bg=self.config.bg_dark, fg=self.config.text_white,
            font=("Arial", 10)
        )
        self.spin_velocidad.pack(side=tk.LEFT, padx=5)
        self.spin_velocidad.delete(0, tk.END)
        self.spin_velocidad.insert(0, "5")
        
        self.lbl_velocidad_maxima = tk.Label(
            frame_velocidad, text="Max: 5 km/h", 
            fg=self.config.accent_lime,
            bg=self.config.bg_dark, font=("Arial", 9)
        )
        self.lbl_velocidad_maxima.pack(side=tk.LEFT, padx=10)
        
        # boton trazar ruta
        self.btn_trazar = tk.Button(
            panel, text="Trazar Ruta", command=self.execute_search,
            bg=self.config.accent_green, fg=self.config.text_white,
            font=self.config.button_font
        )
        self.btn_trazar.pack(pady=30, fill=tk.X, padx=20)
        
        # poner la distancia
        self.lbl_distancia = tk.Label(
            panel, text="Distancia: --", fg=self.config.accent_yellow,
            bg=self.config.bg_dark, font=self.config.label_font
        )
        self.lbl_distancia.pack(pady=10)
        
        # panel derecho (mapa)
        self.canvas = tk.Canvas(self.root, bg="black", highlightthickness=0)
        self.canvas.pack(side=tk.RIGHT, expand=True, fill=tk.BOTH)
        
        # poner imagen del mapa
        try:
            map_path = self.config.map_file
            if not os.path.isabs(map_path):
                base_dir = os.path.dirname(os.path.abspath(__file__))
                map_path = os.path.join(base_dir, map_path)
                
            img_pil = Image.open(map_path)
            
            # aplicar zoom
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
            messagebox.showerror("ERROR", f"No se pudo cargar la imagen: {e}")
        
        self.scale_coordinates()
        self.draw_initial_places()
    
    def draw_initial_places(self) -> None:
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
    
    def execute_search(self) -> None:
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
            messagebox.showerror("ERROR", "Grafo indefinido")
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
            messagebox.showerror("ERROR", "No se encontro un camino entre estos puntos.")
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
        
        # Calcular distancia y tiempo de llegada
        distancia_metros = costo * self.config.metros_px
        distancia_km = distancia_metros / 1000
        
        vehiculo_seleccionado = self.combo_vehiculo.get()
        velocidad_maxima = self.VELOCIDADES_MAXIMAS.get(vehiculo_seleccionado, 5)
        
        try:
            velocidad_usuario = float(self.spin_velocidad.get())
        except ValueError:
            velocidad_usuario = velocidad_maxima
        
        # Validar que no supere la velocidad máxima
        if velocidad_usuario > velocidad_maxima:
            messagebox.showwarning("Límite de velocidad", 
                f"Velocidad máxima para {vehiculo_seleccionado}: {velocidad_maxima} km/h")
            velocidad_usuario = velocidad_maxima
            self.spin_velocidad.delete(0, tk.END)
            self.spin_velocidad.insert(0, str(velocidad_maxima))
        
        if velocidad_usuario <= 0:
            velocidad_usuario = 1
        
        tiempo_horas = distancia_km / velocidad_usuario
        tiempo_minutos = int(tiempo_horas * 60)
        tiempo_segundos = int((tiempo_horas * 3600) % 60)
        
        # formato de tiempo
        if tiempo_minutos > 60:
            horas = tiempo_minutos // 60
            minutos = tiempo_minutos % 60
            tiempo_str = f"{horas}h {minutos}m"
        else:
            tiempo_str = f"{tiempo_minutos}m {tiempo_segundos}s"
        
        # Actualizar etiqueta de distancia y tiempo
        if distancia_metros >= 1000:
            distancia_str = f"{distancia_km:.2f} km"
        else:
            distancia_str = f"{int(distancia_metros)} m"
        
        self.lbl_distancia.config(text=f"Distancia: {distancia_str}\nTiempo ( a {velocidad_usuario:.0f} km/h): {tiempo_str}")
        
        print(f"Ruta encontrada: {path_optima}, Costo: {costo}")
