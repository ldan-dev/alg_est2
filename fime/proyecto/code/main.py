"""
LEONARDO DANIEL AVIÑA NERI
Fecha: 06/05/2026  (dd/mm/aaaa)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
Email: ld.avinaneri@ugto.mx
UDA: 
DESCRIPTION: 

"""

import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import csv
import heapq
import os
import math

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGEN_MAPA = os.path.join(BASE_DIR, "map.jpg")

ARCHIVO_NODOS = os.path.join(BASE_DIR, "nodos.csv")
ARCHIVO_ARISTAS = os.path.join(BASE_DIR, "aristas.csv")

# ==========================================
# 1. COLA DE PRIORIDAD (Requisito: 4 puntos)
# ==========================================
class ColaPrioridad:
    def __init__(self):
        self.elementos = []
    
    def esta_vacia(self):
        return len(self.elementos) == 0
    
    def poner(self, item, prioridad):
        heapq.heappush(self.elementos, (prioridad, item))
    
    def sacar(self):
        return heapq.heappop(self.elementos)[1]

# ==========================================
# 2. ALGORITMOS: DIJKSTRA Y A*
# ==========================================
def calcular_heuristica(coord_actual, coord_meta):
    """Distancia en línea recta (Euclidiana) para A*"""
    return math.sqrt((coord_actual[0] - coord_meta[0])**2 + (coord_actual[1] - coord_meta[1])**2)

def buscar_ruta(grafo, coordenadas, inicio_id, meta_id, algoritmo):
    frontera = ColaPrioridad()
    frontera.poner(inicio_id, 0)
    
    origen = {inicio_id: None}
    costo_acumulado = {inicio_id: 0}

    while not frontera.esta_vacia():
        actual = frontera.sacar()
        
        if actual == meta_id:
            break
            
        if actual not in grafo:
            continue

        for vecino, costo_arista in grafo[actual].items():
            nuevo_costo = costo_acumulado[actual] + costo_arista
            
            if vecino not in costo_acumulado or nuevo_costo < costo_acumulado[vecino]:
                costo_acumulado[vecino] = nuevo_costo
                
                if algoritmo == "A*":
                    prioridad = nuevo_costo + calcular_heuristica(coordenadas[vecino], coordenadas[meta_id])
                else: # Dijkstra
                    prioridad = nuevo_costo
                
                frontera.poner(vecino, prioridad)
                origen[vecino] = actual
                
    return origen, costo_acumulado

def reconstruir_ruta(origen, inicio_id, meta_id):
    ruta = []
    actual = meta_id
    if meta_id not in origen: 
        return [] # No hay ruta posible
    
    while actual != inicio_id:
        ruta.append(actual)
        actual = origen[actual]
    ruta.append(inicio_id)
    ruta.reverse()
    return ruta

# ==========================================
# 3. INTERFAZ GRÁFICA (GUI)
# ==========================================
class AppGPS:
    def __init__(self, root):
        self.root = root
        self.root.title("GPS Los Santos - Algoritmos de Grafos")
        
        # Estructuras de datos
        self.coordenadas = {}
        self.grafo = {}
        self.lugares_nombres = [] # Nombres para el Combobox
        self.nombre_a_id = {}     # Diccionario para traducir de "Nombre" a "Nodo_X"
        self.nodos_info = {}      # Guarda el tipo y nombre de cada nodo
        
        # Factor de conversión (Ajusta este número si quieres que los metros sean más realistas)
        self.metros_por_pixel = 4.028 
        
        self.cargar_datos()
        self.construir_interfaz()

    def cargar_datos(self):
        try:
            # 1. Cargar Nodos
            with open(ARCHIVO_NODOS, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    nodo_id = row['id']
                    x, y = int(row['x']), int(row['y'])
                    tipo = row['tipo']
                    nombre = row['nombre']
                    
                    self.coordenadas[nodo_id] = (x, y)
                    self.nodos_info[nodo_id] = {'tipo': tipo, 'nombre': nombre}
                    
                    # Solo guardamos los "lugares" para mostrarlos en el menú
                    if tipo == 'lugar':
                        self.lugares_nombres.append(nombre)
                        self.nombre_a_id[nombre] = nodo_id
            
            # 2. Cargar Aristas (Grafo Bidireccional)
            with open(ARCHIVO_ARISTAS, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    n1 = row['nodo_origen']
                    n2 = row['nodo_destino']
                    peso = float(row['peso'])
                    
                    if n1 not in self.grafo: self.grafo[n1] = {}
                    if n2 not in self.grafo: self.grafo[n2] = {}
                    
                    # Conectar en ambas direcciones
                    self.grafo[n1][n2] = peso
                    self.grafo[n2][n1] = peso
                    
        except FileNotFoundError as e:
            messagebox.showerror("Error", f"No se encontró un archivo CSV: {e}")
            self.root.destroy()

    def construir_interfaz(self):
        # Panel Izquierdo (Controles)
        panel = tk.Frame(self.root, width=280, bg="#2c3e50")
        panel.pack(side=tk.LEFT, fill=tk.Y)
        
        tk.Label(panel, text="NAVEGADOR", fg="white", bg="#2c3e50", font=("Arial", 14, "bold")).pack(pady=20)
        
        tk.Label(panel, text="Punto de Partida (A):", fg="white", bg="#2c3e50").pack(pady=5)
        self.combo_inicio = ttk.Combobox(panel, values=self.lugares_nombres, state="readonly", width=25)
        self.combo_inicio.pack(padx=10)
        
        tk.Label(panel, text="Punto de Llegada (B):", fg="white", bg="#2c3e50").pack(pady=5)
        self.combo_meta = ttk.Combobox(panel, values=self.lugares_nombres, state="readonly", width=25)
        self.combo_meta.pack(padx=10)
        
        tk.Label(panel, text="Algoritmo:", fg="white", bg="#2c3e50").pack(pady=15)
        self.combo_alg = ttk.Combobox(panel, values=["Dijkstra", "A*"], state="readonly", width=25)
        self.combo_alg.current(1)
        self.combo_alg.pack(padx=10)
        
        self.btn_trazar = tk.Button(panel, text="Trazar Ruta", command=self.ejecutar_busqueda, bg="#27ae60", fg="white", font=("Arial", 11, "bold"))
        self.btn_trazar.pack(pady=30, fill=tk.X, padx=20)
        
        self.lbl_distancia = tk.Label(panel, text="Distancia: --", fg="#f1c40f", bg="#2c3e50", font=("Arial", 12, "bold"))
        self.lbl_distancia.pack(pady=10)

        # Panel Derecho (Mapa)
        self.canvas = tk.Canvas(self.root, bg="black", highlightthickness=0)
        self.canvas.pack(side=tk.RIGHT, expand=True, fill=tk.BOTH)
        
        try:
            # Pon aquí el nombre exacto de tu imagen
            img_pil = Image.open(IMAGEN_MAPA) 
            self.img_mapa = ImageTk.PhotoImage(img_pil)
            self.canvas.create_image(0, 0, anchor=tk.NW, image=self.img_mapa)
            self.root.geometry(f"{img_pil.width + 280}x{img_pil.height}")
        except:
            tk.Label(self.canvas, text="Error: Imagen del mapa no encontrada.", fg="red").pack()

        self.elementos_dibujados = []
        self.dibujar_lugares_iniciales()

    def dibujar_lugares_iniciales(self):
        # Dibuja solo los nodos que son "lugar" (oculta las rutas)
        for nodo_id, coords in self.coordenadas.items():
            if self.nodos_info[nodo_id]['tipo'] == 'lugar':
                x, y = coords
                self.canvas.create_oval(x-5, y-5, x+5, y+5, fill="#3498db", outline="white")

    def ejecutar_busqueda(self):
        nombre_inicio = self.combo_inicio.get()
        nombre_meta = self.combo_meta.get()
        algoritmo = self.combo_alg.get()
        
        if not nombre_inicio or not nombre_meta:
            messagebox.showwarning("Atención", "Selecciona un origen y un destino.")
            return
            
        if nombre_inicio == nombre_meta:
            messagebox.showinfo("Aviso", "Ya estás en tu destino.")
            return

        # Limpiar ruta anterior
        for elemento in self.elementos_dibujados:
            self.canvas.delete(elemento)
        self.elementos_dibujados.clear()
        
        # Convertir los nombres visuales a IDs internos (Ej: "Peluquería" -> "Nodo_5")
        inicio_id = self.nombre_a_id[nombre_inicio]
        meta_id = self.nombre_a_id[nombre_meta]
        
        # Ejecutar A* o Dijkstra
        origen, costos = buscar_ruta(self.grafo, self.coordenadas, inicio_id, meta_id, algoritmo)
        ruta_optima = reconstruir_ruta(origen, inicio_id, meta_id)
        
        if not ruta_optima:
            messagebox.showerror("Error", "No se encontró un camino entre estos puntos.")
            return
            
        # Dibujar la línea de la ruta
        for i in range(len(ruta_optima) - 1):
            x1, y1 = self.coordenadas[ruta_optima[i]]
            x2, y2 = self.coordenadas[ruta_optima[i+1]]
            linea = self.canvas.create_line(x1, y1, x2, y2, fill="#39FF14", width=4, capstyle=tk.ROUND)
            self.elementos_dibujados.append(linea)
            
        # Resaltar inicio y fin
        xi, yi = self.coordenadas[inicio_id]
        xm, ym = self.coordenadas[meta_id]
        p_inicio = self.canvas.create_oval(xi-8, yi-8, xi+8, yi+8, fill="#2ecc71", outline="white", width=2)
        p_meta = self.canvas.create_oval(xm-8, ym-8, xm+8, ym+8, fill="#e74c3c", outline="white", width=2)
        self.elementos_dibujados.extend([p_inicio, p_meta])
        
        # Actualizar etiqueta de distancia
        distancia_pixeles = costos[meta_id]
        distancia_metros = distancia_pixeles * self.metros_por_pixel
        
        if distancia_metros >= 1000:
            self.lbl_distancia.config(text=f"Distancia: {distancia_metros/1000:.2f} km")
        else:
            self.lbl_distancia.config(text=f"Distancia: {int(distancia_metros)} m")

if __name__ == "__main__":
    root = tk.Tk()
    app = AppGPS(root)
    root.mainloop()