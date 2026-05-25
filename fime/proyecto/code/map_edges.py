"""
LEONARDO DANIEL AVIÑA NERI
Fecha: 07/05/2026 (dd/mm/aaaa)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
Email: ld.avinaneri@ugto.mx

Herramienta para crear aristas en el mapa
Haz clic para seleccionar dos nodos y crea conexiones entre ellos
"""
import cv2
import csv
import math
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MAP_FILE = os.path.join(BASE_DIR, "map.jpg")

NODES_FILE = os.path.join(BASE_DIR, "nodes.csv")
EDGES_FILE = os.path.join(BASE_DIR, "edges.csv")

nodos_dict = {}
try:
    with open(NODES_FILE, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:

            nodos_dict[row['id']] = (int(row['x']), int(row['y']))
except FileNotFoundError:
    print(f"ERROR: No se encontro '{NODES_FILE}'")
    exit()

edges_saved = []
nodes_selected = []

def getCloserNode(x: int, y: int) -> str:
    """Busca el nodo mas cercano al clic dentro de un radio de tolerancia"""
    radio_tolerancia = 15  # pixeles de margen
    for id_nodo, (nx, ny) in nodos_dict.items():
        distancia = math.sqrt((x - nx)**2 + (y - ny)**2)
        if distancia < radio_tolerancia:
            return id_nodo
    return None


def clic_edges(event, x: int, y: int, flags, param):
    """Maneja los clics del raton para crear aristas entre nodos."""
    global nodes_selected, imagen
    
    if event == cv2.EVENT_LBUTTONDOWN:  # cv2.setMouseCallback pasa (event, x, y) automaticamente
        nodo_id = getCloserNode(x, y)
        
        if nodo_id:
            nodes_selected.append(nodo_id)
            print(f"Seleccionado: {nodo_id}")
            
            # resaltar temporalmente el nodo seleccionado
            coord = nodos_dict[nodo_id]
            cv2.circle(imagen, coord, 6, (0, 255, 255), -1)  # amarillo es (0,255,255) en BGR, no RGB
            cv2.imshow("Conector de Calles", imagen)
            
            # si ya se seleccionaron 2 nodos, crear la conexion
            if len(nodes_selected) == 2:
                nodo_origen = nodes_selected[0]
                nodo_destino = nodes_selected[1]
                
                # evitar conectar consigo mismo
                if nodo_origen != nodo_destino:
                    coord_origen = nodos_dict[nodo_origen]
                    coord_destino = nodos_dict[nodo_destino]
                    
                    # peso como distancia euclidiana en pixeles. cv2 usa (x,y) de pixel
                    peso = round(math.sqrt((coord_origen[0] - coord_destino[0])**2 + (coord_origen[1] - coord_destino[1])**2), 2)
                    
                    edges_saved.append([nodo_origen, nodo_destino, peso])
                    
                    # cv2.line(imagen, pt1, pt2, color_BGR, grosor). dibuja directamente en imagen
                    cv2.line(imagen, coord_origen, coord_destino, (0, 255, 0), 2)
                    print(f"Conectado: {nodo_origen} <--> {nodo_destino} | Distancia: {peso}")
                
                # Refrescar los colores de los nodos
                for nx, ny in [nodos_dict[nodo_origen], nodos_dict[nodo_destino]]:
                     cv2.circle(imagen, (nx, ny), 4, (0, 0, 255), -1)
                     
                cv2.imshow("Conector de Calles", imagen)
                
                nodes_selected = [] 

imagen = cv2.imread(MAP_FILE)
if imagen is None:
    print(f"ERROR: No se pudo cargar la imagen '{MAP_FILE}'")
    exit()

for id_nodo, (nx, ny) in nodos_dict.items():
    cv2.circle(imagen, (nx, ny), 4, (0, 0, 255), -1)  # dibujar todos nodos en rojo (0,0,255)
    # dibujar solo numero para no saturar pantalla
    numero = id_nodo.split("_")[1] 
    cv2.putText(imagen, numero, (nx+5, ny-5), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)

cv2.imshow("Conector de Calles", imagen)
cv2.setMouseCallback("Conector de Calles", clic_edges)

print("1. clic en un nodo de origen y luego en el nodo de destino")
print("3. presionar 'q' en el teclado para GUARDAR y SALIR")

while True:
    if cv2.waitKey(1) & 0xFF == ord('q'):  # cv2.waitKey retorna codigo ASCII (-1 si ninguna tecla)
        break

with open(EDGES_FILE, mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(["nodo_origen", "nodo_destino", "peso"])
    writer.writerows(edges_saved)

cv2.destroyAllWindows()
print(f"\n\nse han guardado {len(edges_saved)} conexiones en '{EDGES_FILE}")