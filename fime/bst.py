import csv
import json
from collections import deque

class Nodo:
    """Nodo del arbol binario de búsqueda"""
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None  # Hijo izquierdo (valores menores)
        self.derecha = None    # Hijo derecho (valores mayores)

class ArbolByinarioBusqueda:
    """arbol Binario de Búsqueda (BST)"""
    def __init__(self):
        self.raiz = None  # Raiz del arbol

    def insert(self, valor):
        """Inserta un valor en el arbol"""
        if self.raiz is None:
            self.raiz = Nodo(valor)
        else:
            self._insert_recursivo(self.raiz, valor)

    def _insert_recursivo(self, nodo_actual, valor):
        """Función auxiliar recursiva para insertar un nodo"""
        if valor < nodo_actual.valor:
            # Ir al subarbol izquierdo si el valor es menor
            if nodo_actual.izquierda is None:
                nodo_actual.izquierda = Nodo(valor)
            else:
                self._insert_recursivo(nodo_actual.izquierda, valor)
        elif valor > nodo_actual.valor:
            # Ir al subarbol derecho si el valor es mayor
            if nodo_actual.derecha is None:
                nodo_actual.derecha = Nodo(valor)
            else:
                self._insert_recursivo(nodo_actual.derecha, valor)
        else:
            # El valor ya existe, no se inserta duplicado
            pass

    def search(self, valor):
        """Busca un valor en el arbol"""
        return self._search_recursivo(self.raiz, valor)

    def _search_recursivo(self, nodo_actual, valor):
        """Función auxiliar recursiva para buscar un valor"""
        if nodo_actual is None or nodo_actual.valor == valor:
            return nodo_actual
        if valor < nodo_actual.valor:
            # Buscar en el subarbol izquierdo
            return self._search_recursivo(nodo_actual.izquierda, valor)
        # Buscar en el subarbol derecho
        return self._search_recursivo(nodo_actual.derecha, valor)

    # ==================== RECORRIDOS EN PROFUNDIDAD (DFS) ====================
    
    def inorder(self, nodo=None, resultado=None):
        """
        Recorrido InOrder (Izquierda - Raiz - Derecha)
        Al recorrer un BST en InOrder, obtenemos los elementos en orden ascendente
        Útil para: obtener elementos ordenados
        """
        if resultado is None and nodo is None:
            resultado = []
            nodo = self.raiz
        elif resultado is None:
            resultado = []

        if nodo is None:
            return resultado

        self.inorder(nodo.izquierda, resultado)  # Visitar subarbol izquierdo
        resultado.append(nodo.valor)              # Visitar nodo actual
        self.inorder(nodo.derecha, resultado)     # Visitar subarbol derecho

        return resultado
    
    def preorder(self, nodo=None, resultado=None):
        """
        Recorrido PreOrder (Raiz - Izquierda - Derecha)
        Útil para: serializar/copiar un arbol, guardar en archivo
        """
        if resultado is None and nodo is None:
            resultado = []
            nodo = self.raiz
        elif resultado is None:
            resultado = []

        if nodo is None:
            return resultado

        resultado.append(nodo.valor)              # Visitar nodo actual primero
        self.preorder(nodo.izquierda, resultado)  # Visitar subarbol izquierdo
        self.preorder(nodo.derecha, resultado)    # Visitar subarbol derecho

        return resultado
    
    def postorder(self, nodo=None, resultado=None):
        """
        Recorrido PostOrder (Izquierda - Derecha - Raiz)
        Útil para: borrar un arbol (liberar memoria), evaluar expresiones
        """
        if resultado is None and nodo is None:
            resultado = []
            nodo = self.raiz
        elif resultado is None:
            resultado = []

        if nodo is None:
            return resultado

        self.postorder(nodo.izquierda, resultado)  # Visitar subarbol izquierdo
        self.postorder(nodo.derecha, resultado)    # Visitar subarbol derecho
        resultado.append(nodo.valor)               # Visitar nodo actual al final

        return resultado
    
    def inorder_traversal(self):
        """Alias para compatibilidad con código existente"""
        return self.inorder()

    # ==================== RECORRIDO EN ANCHURA (BFS) ====================

    def bfs_iterativo(self):
        """
        Recorrido en anchura (por niveles) usando un ciclo y una cola.
        Visita los nodos nivel por nivel, de izquierda a derecha.
        """
        resultado = []
        if self.raiz is None:
            return resultado

        cola = deque()
        cola.append(self.raiz)

        while cola:                          # while(!q.empty())
            actual = cola.popleft()          # current = q.front(); q.pop()
            resultado.append(actual.valor)   # print(current->value)

            if actual.izquierda is not None: # if current->left != null
                cola.append(actual.izquierda)

            if actual.derecha is not None:   # if current->right != null
                cola.append(actual.derecha)

        return resultado
    

    def bfs_recursivo(self):
        """
        en anchura (por niveles) recursivo
        recorre el arbol una vez por cada nivel,
        visitando solo los nodos a esa profundidad.
        La cola esta implicita en la recursión (el call stack)
        """
        resultado = []
        altura = self._altura(self.raiz)
        for nivel in range(1, altura + 1):
            self._visitar_nivel(self.raiz, nivel, resultado)
        return resultado    

    def _altura(self, nodo):
        """Calcula la altura del arbol de forma recursiva."""
        if nodo is None:
            return 0
        
        # calcular la altura de cada subarbol
        # altura_izq = self.obtener_altura(nodo.izquierda)
        # altura_der = self.obtener_altura(nodo.derecha)
        
        # # retornar la mas grande + 1 (contando el nodo actual)
        # if altura_izq > altura_der:
        #     return altura_izq + 1
        # else:
        #     return altura_der + 1

        return 1 + max(self._altura(nodo.izquierda), self._altura(nodo.derecha))

    def _visitar_nivel(self, nodo, nivel, resultado):
        """
        visita recursivamente solo los nodos que estan en el nivel dado
        nivel=1 es la raiz; en cada llamada recursiva se baja un nivel
        """
        if nodo is None:
            return
        if nivel == 1:
            resultado.append(nodo.valor)  # estamos en el nivel deseado 
        else:
            # bajar al siguiente nivel en ambos subarboles
            self._visitar_nivel(nodo.izquierda, nivel - 1, resultado)
            self._visitar_nivel(nodo.derecha, nivel - 1, resultado)


    # SERIALIZAR

    def serializar_csv(self, ruta_archivo):
        """Serializa el arbol a un archivo CSV usando un recorrido en profundidad (preorder).

        Se escribe una fila por nodo; se usa la cadena 'null' para marcar hijos ausentes
        de manera que la estructura pueda reconstruirse si se desea.
        """
        with open(ruta_archivo, 'w', newline='') as f:
            writer = csv.writer(f)
            self._serializar_preorder(self.raiz, writer)

    def _serializar_preorder(self, nodo, writer):
        """Helper recursivo: escribe el nodo actual, luego sus hijos izquierdo y derecho."""
        if nodo is None:
            writer.writerow(['null'])
            return
        writer.writerow([str(nodo.valor)])
        self._serializar_preorder(nodo.izquierda, writer)
        self._serializar_preorder(nodo.derecha, writer)

    def deserializar_csv(self, ruta_archivo):
        """Lee un CSV creado por `serializar_csv` y reconstruye el arbol.

        El CSV se espera en formato preorder con marcadores 'null' para hijos
        ausentes (una fila por valor). La función establece `self.raiz`.
        """
        with open(ruta_archivo, newline='') as f:
            reader = csv.reader(f)
            tokens = [row[0] for row in reader]

        iterator = iter(tokens)
        self.raiz = self._deserializar_preorder(iterator)

    def serializar_json(self, ruta_archivo):
        """Serializa el arbol a un archivo JSON con estructura anidada.

        El formato es mas legible: cada nodo es un objeto con campos
        `valor`, `izquierda` y `derecha`, donde hijos ausentes son `null`.
        """
        def nodo_a_dict(nodo):
            if nodo is None:
                return None
            return {
                'valor': nodo.valor,
                'izquierda': nodo_a_dict(nodo.izquierda),
                'derecha': nodo_a_dict(nodo.derecha),
            }

        with open(ruta_archivo, 'w', encoding='utf-8') as f:
            json.dump(nodo_a_dict(self.raiz), f, ensure_ascii=False, indent=2)

    def deserializar_json(self, ruta_archivo):
        """Reconstruye el arbol desde el JSON creado por `serializar_json`."""
        def dict_a_nodo(d):
            if d is None:
                return None
            nodo = Nodo(d['valor'])
            nodo.izquierda = dict_a_nodo(d.get('izquierda'))
            nodo.derecha = dict_a_nodo(d.get('derecha'))
            return nodo

        with open(ruta_archivo, encoding='utf-8') as f:
            data = json.load(f)

        self.raiz = dict_a_nodo(data)

    def _deserializar_preorder(self, iterator):
        """Helper recursivo que consume el iterador y reconstruye nodos.

        Lee el siguiente token; si es 'null' devuelve None, en caso
        contrario crea un `Nodo` con el valor (int/float si aplica)
        y reconstruye recursivamente sus hijos izquierdo y derecho.
        """
        try:
            token = next(iterator)
        except StopIteration:
            return None

        if token == 'null':
            return None

        # Intentar convertir a número si es posible
        try:
            valor = int(token)
        except ValueError:
            try:
                valor = float(token)
            except ValueError:
                valor = token

        nodo = Nodo(valor)
        nodo.izquierda = self._deserializar_preorder(iterator)
        nodo.derecha = self._deserializar_preorder(iterator)
        return nodo

    def delete(self, valor):
        """Elimina un valor del arbol"""
        self.raiz = self._delete_recursivo(self.raiz, valor)

    def _delete_recursivo(self, nodo_actual, valor):
        """Función auxiliar recursiva para eliminar un nodo"""
        if nodo_actual is None:
            return nodo_actual

        if valor < nodo_actual.valor:
            # Buscar en el subarbol izquierdo
            nodo_actual.izquierda = self._delete_recursivo(nodo_actual.izquierda, valor)
        elif valor > nodo_actual.valor:
            # Buscar en el subarbol derecho
            nodo_actual.derecha = self._delete_recursivo(nodo_actual.derecha, valor)
        else:
            # Caso 1: Nodo con un solo hijo o sin hijos
            if nodo_actual.izquierda is None:
                return nodo_actual.derecha
            elif nodo_actual.derecha is None:
                return nodo_actual.izquierda

            # Caso 2: Nodo con dos hijos
            # Obtener el sucesor en inorden (el menor en el subarbol derecho)
            nodo_actual.valor = self._min_valor_nodo(nodo_actual.derecha)

            # Eliminar el sucesor en inorden
            nodo_actual.derecha = self._delete_recursivo(nodo_actual.derecha, nodo_actual.valor)

        return nodo_actual

    def _min_valor_nodo(self, nodo):
        """Encuentra el valor minimo en un subarbol (el nodo mas a la izquierda)"""
        actual = nodo
        while actual.izquierda is not None:
            actual = actual.izquierda
        return actual.valor


if __name__ == "__main__":
    bst = ArbolBinarioBusqueda()
    
    # Insertar valores
    valores = [50, 30, 20, 40, 70, 60, 80]
    print(f"Insertando valores: {valores}")
    for v in valores:
        bst.insert(v)

    # Buscar valores
    print(f"Buscar 20: {'Encontrado' if bst.search(20) else 'No encontrado'}")
    print(f"Buscar 90: {'Encontrado' if bst.search(90) else 'No encontrado'}")

    # Recorridos DFS
    print(f"\nRecorrido In-Order (ordenado): {bst.inorder()}")
    print(f"Recorrido Pre-Order (serialización): {bst.preorder()}")
    print(f"Recorrido Post-Order (eliminación): {bst.postorder()}")

    # Recorrido BFS (anchura / por niveles)
    print(f"\nRecorrido BFS iterativo (por niveles): {bst.bfs_iterativo()}")
    print(f"Recorrido BFS recursivo (por niveles): {bst.bfs_recursivo()}")

    # Eliminar valores
    print("Eliminando 20 (hoja)...")
    bst.delete(20)
    print(f"Recorrido In-Order: {bst.inorder_traversal()}")

    print("Eliminando 30 (un hijo)...")
    bst.delete(30)
    print(f"Recorrido In-Order: {bst.inorder_traversal()}")

    print("Eliminando 50 (raiz con dos hijos)...")
    bst.delete(50)
    print(f"Recorrido In-Order: {bst.inorder_traversal()}")

    # Ejemplo: serializar y deserializar el arbol
    csv_path = 'bst_serializado.csv'
    print(f"\nSerializando arbol a {csv_path}...")
    bst.serializar_csv(csv_path)

    print("Reconstruyendo arbol desde CSV en nueva instancia...")
    nuevo_bst = ArbolBinarioBusqueda()
    nuevo_bst.deserializar_csv(csv_path)
    print(f"Recorrido In-Order del arbol deserializado: {nuevo_bst.inorder()}")

    # Ejemplo JSON (mas legible)
    json_path = 'bst_serializado.json'
    print(f"\nSerializando arbol a JSON legible en {json_path}...")
    bst.serializar_json(json_path)

    print("Reconstruyendo arbol desde JSON en nueva instancia...")
    otro_bst = ArbolBinarioBusqueda()
    otro_bst.deserializar_json(json_path)
    print(f"Recorrido In-Order del arbol deserializado desde JSON: {otro_bst.inorder()}")