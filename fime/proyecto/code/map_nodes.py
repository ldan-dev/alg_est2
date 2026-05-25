"""
LEONARDO DANIEL AVIÑA NERI
Fecha: 07/05/2026 (dd/mm/aaaa)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
Email: ld.avinaneri@ugto.mx

Herramienta interactiva para crear nodos en el mapa.
Haz clic para agregar lugares de interes o esquinas de ruta.
"""

import os
import cv2
import csv
import tkinter as tk
from tkinter import simpledialog, messagebox

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MAP_FILE = os.path.join(BASE_DIR, "map.jpg")
NODES_FILE = os.path.join(BASE_DIR, "nodes.csv")

root = tk.Tk()
root.withdraw()

nodes = []
id_contador = 0

def clic_nodes(event, x: int, y: int, flags, param):
    """Maneja los clics del raton para crear nodos en el mapa."""
    global id_contador, imagen
    
    if event == cv2.EVENT_LBUTTONDOWN:  # cv2 eventos: LBUTTONDOWN, RBUTTONDOWN, MOUSEMOVE, etc

        es_lugar = messagebox.askyesno("Tipo de Nodo", "Es este un LUGAR DE INTERES (Peluqueria, Tienda, etc)?\n\n(Si es solo una esquina para la ruta, elige NO)")
        
        tipo = "lugar" if es_lugar else "ruta"
        nombre = ""
        
        if es_lugar:
            nombre = simpledialog.askstring("Nombre del Lugar", "Escribe el nombre del lugar:")
            if not nombre: nombre = f"Lugar_{id_contador}"
        
        node_id = f"node_{id_contador}"
        nodes.append([node_id, x, y, tipo, nombre])
        
        # Dibujar en el mapa para referencia visual
        if tipo == "lugar":
            # Circulo azul y nombre para lugares
            cv2.circle(imagen, (x, y), 6, (255, 0, 0), -1)  # (centro, radio, BGR, -1=llenar) 
            cv2.putText(imagen, nombre, (x + 10, y - 10), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 2)  # cv2 dibuja EN la imagen
        else:
            # rojo pequeno para nodos de ruta
            cv2.circle(imagen, (x, y), 3, (0, 0, 255), -1)
            cv2.putText(imagen, str(id_contador), (x + 5, y - 5), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.4, (200, 200, 200), 1)

        cv2.imshow("Mapeador Pro - GTA", imagen)
        print(f"Registrado: {node_id} | Tipo: {tipo} | Nombre: {nombre}")
        id_contador += 1

# cargar imagen
imagen = cv2.imread(MAP_FILE)
if imagen is None:
    messagebox.showerror("Error", f"No se encontro la imagen {MAP_FILE}")
    exit()

cv2.imshow("Mapeador Pro - GTA", imagen)
cv2.setMouseCallback("Mapeador Pro - GTA", clic_nodes)

print("INSTRUCCIONES:")
print("1. Haz clic en el mapa.")
print("2. Responde a las ventanas emergentes.")
print("3. Presiona 'q' en el teclado para GUARDAR TODO Y SALIR.")

while True:
    # cv2.waitKey(1): espera 1ms sin bloquear. & 0xFF para compatibilidad 64-bit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

with open(NODES_FILE, mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(["id", "x", "y", "tipo", "nombre"])
    writer.writerows(nodes)

cv2.destroyAllWindows()
print(f"\nExito! Se han guardado {len(nodes)} nodos en '{NODES_FILE}'.")