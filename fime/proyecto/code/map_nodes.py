"""
LEONARDO DANIEL AVIÑA NERI
Fecha: 07/05/2026  (dd/mm/aaaa)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
Email: ld.avinaneri@ugto.mx
UDA: 
DESCRIPTION: 
"""

import os
import cv2
import csv
import tkinter as tk
from tkinter import simpledialog, messagebox

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGEN_MAPA = os.path.join(BASE_DIR, "map.jpg")
ARCHIVO_NODOS = os.path.join(BASE_DIR, "nodos.csv")

root = tk.Tk()
root.withdraw()

nodos = []
id_contador = 0

def clic_nodos(event, x, y, flags, param):
    global id_contador, imagen
    
    if event == cv2.EVENT_LBUTTONDOWN:

        es_lugar = messagebox.askyesno("Tipo de Nodo", "¿Es este un LUGAR DE INTERÉS (Peluquería, Tienda, etc)?\n\n(Si es solo una esquina para la ruta, elige NO)")
        
        tipo = "lugar" if es_lugar else "ruta"
        nombre = ""
        
        if es_lugar:
            nombre = simpledialog.askstring("Nombre del Lugar", "Escribe el nombre del lugar:")
            if not nombre: nombre = f"Lugar_{id_contador}" # Nombre genérico si se deja vacío
        
        nodo_id = f"Nodo_{id_contador}"
        nodos.append([nodo_id, x, y, tipo, nombre])
        
        # dibujar en el mapa para referencia visual
        if tipo == "lugar":
            # circulo azul y nombre para lugares
            cv2.circle(imagen, (x, y), 6, (255, 0, 0), -1) 
            cv2.putText(imagen, nombre, (x + 10, y - 10), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 2)
        else:
            # rojo pequeño para nodos de ruta (esquinas)
            cv2.circle(imagen, (x, y), 3, (0, 0, 255), -1)
            cv2.putText(imagen, str(id_contador), (x + 5, y - 5), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.4, (200, 200, 200), 1)

        cv2.imshow("Mapeador Pro - GTA", imagen)
        print(f"Registrado: {nodo_id} | Tipo: {tipo} | Nombre: {nombre}")
        id_contador += 1

# cargar imagen
imagen = cv2.imread(IMAGEN_MAPA)
if imagen is None:
    messagebox.showerror("Error", f"No se encontró la imagen {IMAGEN_MAPA}")
    exit()

cv2.imshow("Mapeador Pro - GTA", imagen)
cv2.setMouseCallback("Mapeador Pro - GTA", clic_nodos)

print("INSTRUCCIONES:")
print("1. Haz clic en el mapa.")
print("2. Responde a las ventanas emergentes.")
print("3. Presiona 'q' en el teclado para GUARDAR TODO Y SALIR.")

while True:
    # que las ventanas de tkinter no bloqueen el proceso
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

with open(ARCHIVO_NODOS, mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(["id", "x", "y", "tipo", "nombre"])
    writer.writerows(nodos)

cv2.destroyAllWindows()
print(f"\n¡Éxito! Se han guardado {len(nodos)} nodos en '{ARCHIVO_NODOS}'.")