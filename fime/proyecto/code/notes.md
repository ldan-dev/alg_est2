# GPS Los Santos - Notas del Proyecto

## 1. Descripción General

**Objetivo:** Implementar un sistema de navegación GPS que encuentra la ruta óptima entre dos ubicaciones en un mapa usando algoritmos de pathfinding. Permite elegir entre **Dijkstra** y **A*** con 3 heurísticas distintas, seleccionar vehículos con límites de velocidad, y visualizar la ruta en tiempo real.

**Stack:** Python 3.7+ | Tkinter (GUI) | PIL (imágenes) | CSV (datos) | Sin dependencias de librerías externas para estructuras de datos.

---

## 2. Arquitectura Modular

El proyecto se divide en **4 archivos principales**:

| Archivo | Responsabilidad |
|---------|-----------------|
| **main.py** | Punto de entrada. Configura UI, carga datos, instancia grafo |
| **graph.py** | Estructura de grafo + algoritmos (Dijkstra, A*) |
| **priority_queue.py** | Cola de prioridad (binary min-heap) sin `heapq` |
| **ui.py** | Interfaz gráfica con tkinter + lógica de visualización |

**División de trabajo:**
- `UIConfig`: Configuración centralizada (colores, fuentes, escala, archivos)
- `UIGps`: GUI y visualización interactiva
- `Graph`: Lógica de pathfinding
- `PriorityQueue`: Estructura soporte para A* y Dijkstra

---

## 3. Métodos Importantes

### UIGps (Interface)
```
load_data()            → Carga CSV de nodos y aristas
build_ui()             → Construye panel control + canvas mapa
execute_search()       → Ejecuta algoritmo, dibuja ruta, calcula tiempo
scale_coordinates()    → Aplica zoom a coordenadas
draw_initial_places()  → Dibuja puntos iniciales con labels
_on_vehiculo_changed() → Actualiza velocidad máx al cambiar vehículo
```

### Graph (Pathfinding)
```
dijkstra(start, goal)           → Retorna (path, costo)
a_star(start, goal, heuristic)  → Retorna (path, costo)
add_node(), get_node()          → CRUD de nodos
add_edge(), delete_edge()       → CRUD de aristas
```

### PriorityQueue (Heap)
```
push(item, priority)  → Inserta con prioridad
pop()                 → Extrae elemento con menor prioridad
peek()                → Consulta sin extraer
is_empty(), size()    → Consultas
```

---

## 4. Algoritmos: Dijkstra y A*

### Dijkstra (Búsqueda de costo mínimo)
Determinista, siempre da el mismo resultado. No usa heurística, solo el costo real acumulado.
Usa una cola de prioridad para explorar nodos con menor costo primero.


**Pseudocódigo:**
```
dijkstra(start, goal):
    distancias = {start: 0, resto: ∞}
    cola_prioridad = [(0, start)]
    visitados = {}
    
    while cola_prioridad no vacía:
        costo_actual, nodo = pop(cola_prioridad)
        
        if nodo en visitados: continue
        visitados[nodo] = True
        
        if nodo == goal: return reconstruir_path()
        
        for vecino, peso in adyacentes[nodo]:
            nuevo_costo = costo_actual + peso
            if nuevo_costo < distancias[vecino]:
                distancias[vecino] = nuevo_costo
                push(cola_prioridad, (nuevo_costo, vecino))
    
    return sin ruta
```

**Garantía:** Encuentra la ruta óptima (más corta).

---

### A* (Búsqueda informada con heurística)
No es determinista (puede explorar diferentes nodos según la heurística). Usa una función de evaluación `f(n) = g(n) + h(n)` donde:
- `g(n)`: Costo real acumulado desde el inicio hasta el nodo `n`
- `h(n)`: Heurística que estima el costo desde `n` hasta el objetivo

**Pseudocódigo:**
```
a_star(start, goal, heuristica):
    g_score = {start: 0}
    f_score = {start: heuristica(start, goal)}
    cola_prioridad = [(f_score[start], start)]
    visitados = {}
    
    while cola_prioridad no vacía:
        f, nodo = pop(cola_prioridad)
        
        if nodo == goal: return reconstruir_path()
        if nodo en visitados: continue
        visitados[nodo] = True
        
        for vecino, peso in adyacentes[nodo]:
            nuevo_g = g_score[nodo] + peso
            
            if nuevo_g < g_score.get(vecino, ∞):
                g_score[vecino] = nuevo_g
                h_score = heuristica(vecino, goal)
                f_score[vecino] = nuevo_g + h_score
                push(cola_prioridad, (f_score[vecino], vecino))
    
    return sin ruta
```

**Diferencia clave:** A* usa `f = g + h` (costo real + heurística estimada) para priorizar nodos. Dijkstra solo usa `g` (costo real).

**Resultado:** A* es más rápido pero necesita una heurística admisible (no sobrestima).

---

### Qué es una Heurística


Una **heurística** es una función que **estima** la distancia mínima desde un nodo actual hasta el objetivo. Es un "atajo inteligente" que dice "cuánto me falta aproximadamente para llegar".

**Propiedades críticas:**
- **Admisible:** Nunca sobrestima (siempre ≤ distancia real). Garantiza encontrar la ruta óptima.
- **Consistente:** h(nodo) ≤ peso_arista + h(siguiente). Evita reabrir nodos.
- **Sin exploración:** Usa solo coordenadas, NO explora el grafo.

**Por qué importa en A*:**
- A* usa `f = g + h` para priorizar: "costo real + estimación"
- Heurística buena → menos nodos explorados → más rápido
- Heurística perfecta → explora solo la ruta óptima
- Heurística nula (h=0) → A* se convierte en Dijkstra

---

### Heurísticas Implementadas

#### 1. **Euclidean** (Distancia en línea recta)

```python
h = sqrt((x_goal - x_actual)² + (y_goal - y_actual)²)
```

**Visualización (en 2D):**
```
        Goal (8, 6)
         *
        /|
       / |
      /  | h = sqrt(4² + 3²) = 5
     /   |
    *----+
 Actual(4,3)
```

**Características:**
- La **más permisiva** (da estimaciones más bajas)
- Funciona bien en mapas donde **puedes ir en línea recta**
- **No siempre es admisible** si hay obstáculos (sobrestima distancia real)
- En nuestro proyecto: funciona porque el grafo es denso

**Cuándo usar:**
- Mapas sin obstáculos claros
- Terreno abierto
- Cuando velocidad es crítica

---

#### 2. **Manhattan** (Distancia de grid/taxi)

```python
h = |x_goal - x_actual| + |y_goal - y_actual|
```

**Visualización:**
```
        Goal (8, 6)
         *
         |
         +--+
         |  |
         |  +--+
         |     |
         *-----+
      Actual(4,3)
         
h = |8-4| + |6-3| = 4 + 3 = 7
```

**Características:**
- Asume que **solo puedes moverte horizontalmente o verticalmente** (como en un taxi por calles)
- **Más restrictiva** que Euclidean (da estimaciones más altas)
- **Siempre admisible** en grids ortogonales
- En nuestro proyecto: da mejor estimación que Euclidean

**Cuándo usar:**
- Mapas con grids rectangulares
- Ciudades con calles orthogonales
- Cuando hay poca libertad de movimiento

---

#### 3. **Chebyshev** (Distancia 8-direccional)

```python
h = max(|x_goal - x_actual|, |y_goal - y_actual|)
```

**Visualización:**
```
        Goal (8, 6)
         *
        /|
       / | h = max(4, 3) = 4
      /  |
     *---+
  Actual(4,3)
```

**Características:**
- Asume que **puedes moverte en 8 direcciones** (arriba, abajo, izquierda, derecha, diagonales)
- Una diagonal cuenta como 1 movimiento (igual que horizontal/vertical)
- Está **entre Euclidean y Manhattan** en restrictividad
- **Admisible** para movimiento 8-direccional
- En nuestro proyecto: más realista que Manhattan

**Cuándo usar:**
- Juegos 2D con movimiento en 8 direcciones
- Robots que pueden girar 45°
- Mapas con movimiento diagonal permitido

---

### Comparación Visual: Desde A→B

Nodo actual: **(2,2)**, Objetivo: **(8,8)**

```
h_euclidean  = sqrt((8-2)² + (8-2)²) = sqrt(72) ≈ 8.49
h_manhattan  = |8-2| + |8-2|        = 6 + 6 = 12
h_chebyshev  = max(|8-2|, |8-2|)    = max(6, 6) = 6
```

**Ranking de "permisividad":**
```
Euclidean (8.49) < Chebyshev (6) < Manhattan (12)
  ↑ Más optimista           ↑ Más pesimista
```

**Impacto en A*:**
```
- Euclidean:  Explora MUCHOS nodos (porque h es baja, prioriza mal)
- Chebyshev:  Explora MENOS nodos (balance)
- Manhattan:  Explora POCOS nodos (porque h es alta, prioriza bien)
```

**Pero recuerda:** Manhattan que no sobrestima es mejor en grids puros. Euclidean es más "optimista" pero funciona en espacios continuos.

---

### Por qué 3 Heurísticas en el Proyecto

El proyecto implementa las 3 para **comparar rendimiento**:

| Heurística | Nodos explorados | Velocidad | Admisibilidad | Mejor para |
|------------|------------------|-----------|---------------|-----------|
| Euclidean  | Muchos | Lenta | Sí (sin obstáculos) | Espacios abiertos |
| Chebyshev  | Pocos | Rápida | Sí (8-dir) | Balance general |
| Manhattan  | Muy pocos | Muy rápida | Sí (grids) | Mapas gridificados |

**En la UI:** Usuarios pueden elegir `A* (euclidean)`, `A* (manhattan)`, o `A* (chebyshev)` y ver diferencias de velocidad.

---

### Implementación en el Código

```python
# En graph.py
def _heuristic_euclidean(self, node_a, node_b) -> float:
    x1, y1 = self.nodes[node_a]['coords']
    x2, y2 = self.nodes[node_b]['coords']
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

def _heuristic_manhattan(self, node_a, node_b) -> float:
    x1, y1 = self.nodes[node_a]['coords']
    x2, y2 = self.nodes[node_b]['coords']
    return abs(x2 - x1) + abs(y2 - y1)

def _heuristic_chebyshev(self, node_a, node_b) -> float:
    x1, y1 = self.nodes[node_a]['coords']
    x2, y2 = self.nodes[node_b]['coords']
    return max(abs(x2 - x1), abs(y2 - y1))
```

**Uso en A*:**
```python
# Dentro del loop de A*
h_score = self._heuristic_manhattan(vecino, goal)  # Elige la heurística
f_score[vecino] = g_score[vecino] + h_score
```

---

### Ejemplo Práctico: De Cluckin Bell Norden a Pizza Stack

**Supongamos:**
- Cluckin Bell Norden: (630, 450)
- Pizza Stack: (700, 500)

```python
dx = 700 - 630 = 70
dy = 500 - 450 = 50

h_euclidean = sqrt(70² + 50²) = sqrt(7400) ≈ 86.02
h_manhattan = |70| + |50| = 120
h_chebyshev = max(70, 50) = 70
```

**En el flujo de A*:**
- Algoritmo calcula g (costo real acumulado)
- Suma h (estimación a meta)
- `f = g + h` → Prioridad en la cola
- Con h más alta (Manhattan) → Mayor prioridad → Explora menos

**Diferencia de rendimiento:**
- Con Euclidean: Podría explorar 50-100 nodos antes de llegar
- Con Manhattan: Podría explorar solo 20-30 nodos
- Con Chebyshev: Balance intermedio (~30-50 nodos)

---

## 5. Implementación en el Código

### Graph - Estructura de Datos
```python
self.adj = {
    'node_1': {'node_2': 10.5, 'node_3': 20.0},
    'node_2': {'node_1': 10.5},
    ...
}
self.nodes = {
    'node_1': {'tipo': 'lugar', 'nombre': 'Cluckin Bell Norden'}
    ...
}
```

**Matriz de adyacencia:** Diccionario anidado. O(1) para acceso de aristas.

### PriorityQueue - Binary Min-Heap
```python
self.heap = [
    (priority0, item0),
    (priority1, item1),
    ...
]
```
- **push:** Inserta al final, burbujea hacia arriba O(log n)
- **pop:** Extrae raíz (menor prioridad), burbujea hacia abajo O(log n)
- **Invariante:** heap[i] ≤ heap[2i+1] y heap[2i+2]

---

## 6. Mapeo de Nodos y Aristas

### Cargar desde CSV

**nodes.csv:**
```
id,x,y,tipo,nombre
node_0,512,380,punto,Punto 0
node_53,630,450,lugar,Cluckin Bell Norden
...
```

**edges.csv:**
```
node_origen,node_destino,peso
node_0,node_1,15.32
node_1,node_2,12.45
...
```

### Procesamiento

1. `load_data()` lee CSV → crea `coordenadas_original` (pixel positions)
2. `coordenadas_original` se almacena sin modificar
3. `scale_coordinates()` aplica zoom: `nueva_coord = coord * zoom_level`
4. Grafo se construye en `main.py` con aristas bidireccionales (fix crítico para rutas)

---

## 7. Tipos de Nodos

| Tipo | Propósito | Visualización |
|------|-----------|---------------|
| `'lugar'` | Ubicaciones nombradas (destinos) | Círculo azul + label |
| `'punto'` | Intersecciones/intermedios | No se dibujan (solo en rutas) |

**Nombres únicos:** Los 14 lugares duplicados se resuelven con sufijos direccionales alemanes:
- Norden, Nordosten, Osten, Südosten, Süden, Südwesten, Westen, Nordwesten

---

## 8. Visualización en Canvas

### Dibujar un Punto

```python
canvas.create_oval(
    x - radio, y - radio,
    x + radio, y + radio,
    fill='#3498db',        # Color azul
    outline='white'        # Borde blanco
)
```
- **Oval:** Se especifica por rectángulo delimitador (x1,y1,x2,y2)

### Dibujar una Línea (Ruta)

```python
canvas.create_line(
    x1, y1, x2, y2,
    fill='#39FF14',        # Verde lima (ruta)
    width=4,               # Grosor
    capstyle=tk.ROUND      # Puntas redondeadas
)
```

### Dibujar Labels (Nombres)

```python
# Efecto outline: 8 capas negras + 1 blanca centrada
for offset_x in [-1, 0, 1]:
    for offset_y in [-1, 0, 1]:
        if offset_x != 0 or offset_y != 0:
            canvas.create_text(x + offset_x, y + offset_y,
                text=nombre, fill='black', font=('Arial', 10, 'bold'))

# Texto blanco principal
canvas.create_text(x, y,
    text=nombre, fill='white', font=('Arial', 10, 'bold'))
```

**Resultado:** Texto legible con outline negro (contraste).

---

## 9. Cómo Funciona una App con Tkinter

### Estructura Base

```python
import tkinter as tk
from tkinter import ttk

# 1. Crear ventana raíz
root = tk.Tk()
root.title("Mi App")
root.geometry("800x600")

# 2. Crear widgets
label = tk.Label(root, text="Hola")
label.pack()

button = tk.Button(root, text="Click", command=callback)
button.pack()

# 3. Event loop
root.mainloop()  # Ejecuta hasta que cierre ventana
```

### Geometría (Pack, Grid, Place)

- **pack():** Apila widgets automáticamente (fill=tk.X, padx, pady)
- **grid():** Tabla (row, column, rowspan, columnspan)
- **place():** Posición absoluta (x, y)

**Nuestro proyecto usa pack()** para simplificar layouts.

### Canvas (Dibujo)

```python
canvas = tk.Canvas(root, width=800, height=600, bg='black')
canvas.pack()

# Dibujar
canvas.create_oval(x, y, x+r, y+r, fill='blue')
canvas.create_line(x1, y1, x2, y2, fill='green', width=2)
canvas.create_text(x, y, text='Texto', fill='white')

# Borrar
canvas.delete(elemento_id)
canvas.delete('all')  # Borra todo
```

### Combobox (Dropdown)

```python
from tkinter import ttk
combo = ttk.Combobox(root, values=['Opción1', 'Opción2'],
    state='readonly', width=25)
combo.current(0)  # Selecciona índice 0
combo.pack()

# Leer valor
valor = combo.get()

# Evento al cambiar
combo.bind('<<ComboboxSelected>>', callback)
```

### Spinbox (Entrada numérica con +/-)

```python
spin = tk.Spinbox(root, from_=0, to=200, width=10)
spin.insert(0, '50')  # Valor inicial
spin.pack()

valor = float(spin.get())
```

### Event Binding

```python
# Entrada de teclado
widget.bind('<KeyPress>', callback)
widget.bind('<Button-1>', callback_click)

# Combobox
widget.bind('<<ComboboxSelected>>', callback)
```

### Mainloop = Event Loop

```python
root.mainloop()
```

Ejecuta **bucle infinito** que:
1. Espera eventos (click, tecla, redimensionamiento)
2. Ejecuta callbacks asociados
3. Refresca pantalla
4. Repite hasta que el usuario cierre la ventana

---

## 10. Flujo de Ejecución

```
main.py
  ↓
1. UIConfig: Carga configuración (colores, escala, archivos)
  ↓
2. UIGps.__init__(): Instancia UI
  ↓
3. load_data(): Lee nodes.csv y edges.csv
  ↓
4. Graph: Construye grafo bidireccional
  ↓
5. build_ui(): Crea canvas, combobox, botones
  ↓
6. draw_initial_places(): Dibuja puntos iniciales
  ↓
7. root.mainloop(): Espera interacción del usuario
  ↓
8. Usuario selecciona origen/destino → execute_search()
  ↓
9. graph.dijkstra() o graph.a_star() → calcula ruta
  ↓
10. Dibuja líneas + calcula distancia + tiempo
```

---

## 11. Resumen Técnico

- **Paradigma:** Orientado a objetos (OOP)
- **Complejidad Dijkstra:** O((V+E) log V) con binary heap
- **Complejidad A*:** O((V+E) log V) con buena heurística (igual pero en práctica más rápido)
- **Espacio:** O(V) para visitados + O(log V) para heap
- **Datos:** ~430 nodos, ~800 aristas (grafo conexo no ponderado)
- **Escala:** 4.028 metros/pixel (ajustable)
