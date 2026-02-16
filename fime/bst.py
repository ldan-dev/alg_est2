import csv
import json

class Nodo:
    """Nodo del árbol binario de búsqueda"""
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None  # Hijo izquierdo (valores menores)
        self.derecha = None    # Hijo derecho (valores mayores)

class ArbolBinarioBusqueda:
    """Árbol Binario de Búsqueda (BST)"""
    def __init__(self):
        self.raiz = None  # Raíz del árbol

    def insert(self, valor):
        """Inserta un valor en el árbol"""
        if self.raiz is None:
            self.raiz = Nodo(valor)
        else:
            self._insert_recursivo(self.raiz, valor)

    def _insert_recursivo(self, nodo_actual, valor):
        """Función auxiliar recursiva para insertar un nodo"""
        if valor < nodo_actual.valor:
            # Ir al subárbol izquierdo si el valor es menor
            if nodo_actual.izquierda is None:
                nodo_actual.izquierda = Nodo(valor)
            else:
                self._insert_recursivo(nodo_actual.izquierda, valor)
        elif valor > nodo_actual.valor:
            # Ir al subárbol derecho si el valor es mayor
            if nodo_actual.derecha is None:
                nodo_actual.derecha = Nodo(valor)
            else:
                self._insert_recursivo(nodo_actual.derecha, valor)
        else:
            # El valor ya existe, no se inserta duplicado
            pass

    def search(self, valor):
        """Busca un valor en el árbol"""
        return self._search_recursivo(self.raiz, valor)

    def _search_recursivo(self, nodo_actual, valor):
        """Función auxiliar recursiva para buscar un valor"""
        if nodo_actual is None or nodo_actual.valor == valor:
            return nodo_actual
        if valor < nodo_actual.valor:
            # Buscar en el subárbol izquierdo
            return self._search_recursivo(nodo_actual.izquierda, valor)
        # Buscar en el subárbol derecho
        return self._search_recursivo(nodo_actual.derecha, valor)

    # ==================== RECORRIDOS EN PROFUNDIDAD (DFS) ====================
    
    def inorder(self, nodo=None, resultado=None):
        """
        Recorrido InOrder (Izquierda - Raíz - Derecha)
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

        self.inorder(nodo.izquierda, resultado)  # Visitar subárbol izquierdo
        resultado.append(nodo.valor)              # Visitar nodo actual
        self.inorder(nodo.derecha, resultado)     # Visitar subárbol derecho

        return resultado
    
    def preorder(self, nodo=None, resultado=None):
        """
        Recorrido PreOrder (Raíz - Izquierda - Derecha)
        Útil para: serializar/copiar un árbol, guardar en archivo
        """
        if resultado is None and nodo is None:
            resultado = []
            nodo = self.raiz
        elif resultado is None:
            resultado = []

        if nodo is None:
            return resultado

        resultado.append(nodo.valor)              # Visitar nodo actual primero
        self.preorder(nodo.izquierda, resultado)  # Visitar subárbol izquierdo
        self.preorder(nodo.derecha, resultado)    # Visitar subárbol derecho

        return resultado
    
    def postorder(self, nodo=None, resultado=None):
        """
        Recorrido PostOrder (Izquierda - Derecha - Raíz)
        Útil para: borrar un árbol (liberar memoria), evaluar expresiones
        """
        if resultado is None and nodo is None:
            resultado = []
            nodo = self.raiz
        elif resultado is None:
            resultado = []

        if nodo is None:
            return resultado

        self.postorder(nodo.izquierda, resultado)  # Visitar subárbol izquierdo
        self.postorder(nodo.derecha, resultado)    # Visitar subárbol derecho
        resultado.append(nodo.valor)               # Visitar nodo actual al final

        return resultado
    
    def inorder_traversal(self):
        """Alias para compatibilidad con código existente"""
        return self.inorder()

    def serializar_csv(self, ruta_archivo):
        """Serializa el árbol a un archivo CSV usando un recorrido en profundidad (preorder).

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
        """Lee un CSV creado por `serializar_csv` y reconstruye el árbol.

        El CSV se espera en formato preorder con marcadores 'null' para hijos
        ausentes (una fila por valor). La función establece `self.raiz`.
        """
        with open(ruta_archivo, newline='') as f:
            reader = csv.reader(f)
            tokens = [row[0] for row in reader]

        iterator = iter(tokens)
        self.raiz = self._deserializar_preorder(iterator)

    def serializar_json(self, ruta_archivo):
        """Serializa el árbol a un archivo JSON con estructura anidada.

        El formato es más legible: cada nodo es un objeto con campos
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
        """Reconstruye el árbol desde el JSON creado por `serializar_json`."""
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
        """Elimina un valor del árbol"""
        self.raiz = self._delete_recursivo(self.raiz, valor)

    def _delete_recursivo(self, nodo_actual, valor):
        """Función auxiliar recursiva para eliminar un nodo"""
        if nodo_actual is None:
            return nodo_actual

        if valor < nodo_actual.valor:
            # Buscar en el subárbol izquierdo
            nodo_actual.izquierda = self._delete_recursivo(nodo_actual.izquierda, valor)
        elif valor > nodo_actual.valor:
            # Buscar en el subárbol derecho
            nodo_actual.derecha = self._delete_recursivo(nodo_actual.derecha, valor)
        else:
            # Caso 1: Nodo con un solo hijo o sin hijos
            if nodo_actual.izquierda is None:
                return nodo_actual.derecha
            elif nodo_actual.derecha is None:
                return nodo_actual.izquierda

            # Caso 2: Nodo con dos hijos
            # Obtener el sucesor en inorden (el menor en el subárbol derecho)
            nodo_actual.valor = self._min_valor_nodo(nodo_actual.derecha)

            # Eliminar el sucesor en inorden
            nodo_actual.derecha = self._delete_recursivo(nodo_actual.derecha, nodo_actual.valor)

        return nodo_actual

    def _min_valor_nodo(self, nodo):
        """Encuentra el valor mínimo en un subárbol (el nodo más a la izquierda)"""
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

    # Eliminar valores
    print("Eliminando 20 (hoja)...")
    bst.delete(20)
    print(f"Recorrido In-Order: {bst.inorder_traversal()}")

    print("Eliminando 30 (un hijo)...")
    bst.delete(30)
    print(f"Recorrido In-Order: {bst.inorder_traversal()}")

    print("Eliminando 50 (raíz con dos hijos)...")
    bst.delete(50)
    print(f"Recorrido In-Order: {bst.inorder_traversal()}")

    # Ejemplo: serializar y deserializar el árbol
    csv_path = 'bst_serializado.csv'
    print(f"\nSerializando árbol a {csv_path}...")
    bst.serializar_csv(csv_path)

    print("Reconstruyendo árbol desde CSV en nueva instancia...")
    nuevo_bst = ArbolBinarioBusqueda()
    nuevo_bst.deserializar_csv(csv_path)
    print(f"Recorrido In-Order del árbol deserializado: {nuevo_bst.inorder()}")

    # Ejemplo JSON (más legible)
    json_path = 'bst_serializado.json'
    print(f"\nSerializando árbol a JSON legible en {json_path}...")
    bst.serializar_json(json_path)

    print("Reconstruyendo árbol desde JSON en nueva instancia...")
    otro_bst = ArbolBinarioBusqueda()
    otro_bst.deserializar_json(json_path)
    print(f"Recorrido In-Order del árbol deserializado desde JSON: {otro_bst.inorder()}")