"""
LEONARDO DANIEL AVIÑA NERI
Fecha: 07/05/2026  (dd/mm/aaaa)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
Email: ld.avinaneri@ugto.mx
UDA: 
DESCRIPTION: 

"""
import cv2
import csv
import math
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGEN_MAPA = os.path.join(BASE_DIR, "map.jpg")

ARCHIVO_NODOS = os.path.join(BASE_DIR, "nodos.csv")
ARCHIVO_ARISTAS = os.path.join(BASE_DIR, "aristas.csv")

nodos_dict = {}
try:
    with open(ARCHIVO_NODOS, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:

            nodos_dict[row['id']] = (int(row['x']), int(row['y']))
except FileNotFoundError:
    print(f"Error: No se encontró '{ARCHIVO_NODOS}'. ¡Ejecuta el mapeador de nodos primero!")
    exit()

aristas_registradas = []
nodos_seleccionados = []

def obtener_nodo_cercano(x, y):
    """Busca el nodo más cercano al clic del usuario dentro de un radio."""
    radio_tolerancia = 15 # Píxeles de margen de error al hacer clic
    for id_nodo, (nx, ny) in nodos_dict.items():
        distancia = math.sqrt((x - nx)**2 + (y - ny)**2)
        if distancia < radio_tolerancia:
            return id_nodo
    return None

def clic_aristas(event, x, y, flags, param):
    global nodos_seleccionados, imagen
    
    if event == cv2.EVENT_LBUTTONDOWN:
        nodo_id = obtener_nodo_cercano(x, y)
        
        if nodo_id:
            nodos_seleccionados.append(nodo_id)
            print(f"Seleccionado: {nodo_id}")
            
            # resaltar el nodo seleccionado temporalmente
            coord = nodos_dict[nodo_id]
            cv2.circle(imagen, coord, 6, (0, 255, 255), -1) # zmarillo
            cv2.imshow("Conector de Calles", imagen)
            
            # si ya elegimos 2 nodos, creamos la conexion
            if len(nodos_seleccionados) == 2:
                nodo_origen = nodos_seleccionados[0]
                nodo_destino = nodos_seleccionados[1]
                
                # evitar conectar un nodo consigo mismo
                if nodo_origen != nodo_destino:
                    coord_origen = nodos_dict[nodo_origen]
                    coord_destino = nodos_dict[nodo_destino]
                    
                    # calcular el peso (distancia Euclidiana)
                    peso = round(math.sqrt((coord_origen[0] - coord_destino[0])**2 + (coord_origen[1] - coord_destino[1])**2), 2)
                    
                    aristas_registradas.append([nodo_origen, nodo_destino, peso])
                    
                    # dibujar la linea verde definitiva
                    cv2.line(imagen, coord_origen, coord_destino, (0, 255, 0), 2)
                    print(f"Conectado: {nodo_origen} <--> {nodo_destino} | Distancia: {peso}")
                
                # refrescar los colores de los nodos (quitar el amarillo)
                for nx, ny in [nodos_dict[nodo_origen], nodos_dict[nodo_destino]]:
                     cv2.circle(imagen, (nx, ny), 4, (0, 0, 255), -1)
                     
                cv2.imshow("Conector de Calles", imagen)
                
                nodos_seleccionados = [] 

imagen = cv2.imread(IMAGEN_MAPA)
if imagen is None:
    print(f"Error: No se pudo cargar la imagen '{IMAGEN_MAPA}'")
    exit()

for id_nodo, (nx, ny) in nodos_dict.items():
    cv2.circle(imagen, (nx, ny), 4, (0, 0, 255), -1)
    #dibujar solo el número (ej. "0" en vez de "Nodo_271") para no saturar la pantalla
    numero = id_nodo.split("_")[1] 
    cv2.putText(imagen, numero, (nx+5, ny-5), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)

cv2.imshow("Conector de Calles", imagen)
cv2.setMouseCallback("Conector de Calles", clic_aristas)

print("\n--- INSTRUCCIONES ---")
print("1. Haz clic en un nodo de origen y luego en el nodo de destino.")
print("2. Verás una línea verde conectándolos y se calculará su peso.")
print("3. Presiona 'q' en el teclado para GUARDAR y SALIR.")

while True:
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

with open(ARCHIVO_ARISTAS, mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(["nodo_origen", "nodo_destino", "peso"])
    writer.writerows(aristas_registradas)

cv2.destroyAllWindows()
print(f"\n¡Éxito! Se han guardado {len(aristas_registradas)} conexiones en '{ARCHIVO_ARISTAS}'.")