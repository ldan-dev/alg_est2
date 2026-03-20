"""
LEONARDO DANIEL AVIÑA NERI
Fecha: 20/03/2026  (dd/mm/aaaa)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
Email: ld.avinaneri@ugto.mx
DESCRIPTION: 
- Estructura balanceada para busqueda, insercion y eliminacion.
- Guarda varias llaves por nodo.
- Mantiene altura baja.

Complejidad:
- Buscar: O(log n)
- Insertar: O(log n)
- Eliminar: O(log n)
- Recorridos: O(n)

Cuando usarlo:
- Mucha informacion ordenada.
- Casos tipo indice de base de datos o sistema de archivos.

Cuando no usarlo:
- Muy pocos datos.
- Necesidad de acceso por hash puro.
"""


class Node:
    """Nodo de Arbol B.

    Se separa en una clase propia para que el arbol sea mas claro y modular.
    """

    def __init__(self, leaf=False):
        self.leaf = leaf  # Marca si el nodo es hoja para decidir como recorrerlo.
        self.keys = []  # Guarda llaves ordenadas del nodo.
        self.children = []  # Guarda referencias a hijos cuando no es hoja.


class BTree:
    """Arbol B simple y funcional.

    - t: grado minimo.
    - max keys por nodo: 2*t - 1
    - min keys por nodo (excepto raiz): t - 1
    """

    def __init__(self, t=2):
        # En un Arbol B valido, t debe ser al menos 2.
        if t < 2:
            t = 2
        self.t = t  # Guardamos grado minimo.
        self.root = Node(leaf=True)  # Iniciamos con raiz hoja vacia.

    # ----------------------
    # Busqueda
    # ----------------------
    def search_recursive(self, key, node=None):
        # Si no mandan nodo, iniciamos desde la raiz.
        if node is None:
            node = self.root

        # i encontrara la primera llave >= key.
        i = 0
        while i < len(node.keys) and node.keys[i] < key:
            i += 1

        # Si key coincide con la llave en i, ya se encontro.
        if i < len(node.keys) and node.keys[i] == key:
            return node, i

        # Si ya estamos en hoja y no se encontro, no existe.
        if node.leaf:
            return None

        # Bajamos al hijo correcto segun i.
        return self.search_recursive(key, node.children[i])

    def search_iterative(self, key):
        node = self.root  # Iniciamos siempre en la raiz.
        while True:
            # Mismo criterio de busqueda: primera posicion >= key.
            i = 0
            while i < len(node.keys) and node.keys[i] < key:
                i += 1

            # Si coincide en este nodo, terminamos.
            if i < len(node.keys) and node.keys[i] == key:
                return node, i

            # Si no coincide y es hoja, no existe.
            if node.leaf:
                return None

            # Si no es hoja, seguimos al hijo correcto.
            node = node.children[i]

    def contains(self, key):
        # Wrapper simple para preguntar existencia booleana.
        return self.search_iterative(key) is not None

    # ----------------------
    # Insercion
    # ----------------------
    def insert(self, key):
        # Evitamos duplicados para mantener conjunto de llaves unicas.
        if self.contains(key):
            return False

        root = self.root
        # Si raiz esta llena, la partimos primero para no bajar a nodos llenos.
        if len(root.keys) == 2 * self.t - 1:
            new_root = Node(leaf=False)
            new_root.children.append(root)  # Raiz actual pasa a ser hijo.
            self._split_child(new_root, 0)  # Partimos ese hijo lleno.
            self.root = new_root  # Actualizamos referencia de raiz.

        # Insercion real en un nodo que ya no esta lleno.
        self._insert_non_full(self.root, key)
        return True

    def _split_child(self, parent, i):
        # Se divide un hijo lleno en dos, subiendo su llave media al padre.
        t = self.t
        full = parent.children[i]  # Hijo lleno.
        sibling = Node(leaf=full.leaf)  # Nuevo hermano derecho.

        median = full.keys[t - 1]  # Llave media que subira.
        sibling.keys = full.keys[t:]  # Llaves derechas para hermano.
        full.keys = full.keys[: t - 1]  # Llaves izquierdas se quedan.

        # Si no es hoja, tambien hay que repartir hijos.
        if not full.leaf:
            sibling.children = full.children[t:]
            full.children = full.children[:t]

        # Insertamos en padre la nueva estructura resultante del split.
        parent.children.insert(i + 1, sibling)
        parent.keys.insert(i, median)

    def _insert_non_full(self, node, key):
        # i se usa para desplazar y encontrar posicion final.
        i = len(node.keys) - 1

        # Caso hoja: solo insertamos en orden dentro del arreglo de llaves.
        if node.leaf:
            node.keys.append(None)  # Hueco temporal para desplazar a la derecha.
            while i >= 0 and key < node.keys[i]:
                node.keys[i + 1] = node.keys[i]
                i -= 1
            node.keys[i + 1] = key
            return

        # Caso interno: buscamos hijo al que debemos bajar.
        while i >= 0 and key < node.keys[i]:
            i -= 1
        i += 1

        # Si el hijo esta lleno, lo partimos antes de bajar.
        if len(node.children[i].keys) == 2 * self.t - 1:
            self._split_child(node, i)
            # Tras split, decidimos si bajar al hijo derecho.
            if key > node.keys[i]:
                i += 1

        # Repetimos el proceso en el hijo ya seguro (no lleno).
        self._insert_non_full(node.children[i], key)

    # ----------------------
    # Eliminacion
    # ----------------------
    def delete(self, key):
        # Si no existe, no hay nada que eliminar.
        if not self.contains(key):
            return False

        # Eliminamos recursivamente desde raiz.
        self._delete(self.root, key)

        # Si raiz queda vacia y tenia hijos, reducimos altura del arbol.
        if len(self.root.keys) == 0 and not self.root.leaf:
            self.root = self.root.children[0]

        return True

    def _delete(self, node, key):
        t = self.t
        # Buscamos primera posicion >= key.
        i = 0
        while i < len(node.keys) and node.keys[i] < key:
            i += 1

        # Si esta en este nodo, se atiende segun sea hoja o interno.
        if i < len(node.keys) and node.keys[i] == key:
            if node.leaf:
                node.keys.pop(i)
            else:
                self._delete_internal(node, i)
            return

        # Si es hoja y no estaba aqui, no existe.
        if node.leaf:
            return

        # Antes de bajar, garantizamos hijo con al menos t llaves.
        if len(node.children[i].keys) < t:
            self._fill(node, i)

        # Si hubo merge puede cambiar indice de bajada.
        if i > len(node.keys):
            self._delete(node.children[i - 1], key)
        else:
            self._delete(node.children[i], key)

    def _delete_internal(self, node, i):
        # Eliminar en nodo interno requiere reemplazar por pred o succ.
        t = self.t
        key = node.keys[i]

        # Si hijo izquierdo tiene suficientes llaves, usamos predecesor.
        if len(node.children[i].keys) >= t:
            pred = self._get_predecessor(node, i)
            node.keys[i] = pred
            self._delete(node.children[i], pred)
        # Si no, pero derecho si tiene suficientes, usamos sucesor.
        elif len(node.children[i + 1].keys) >= t:
            succ = self._get_successor(node, i)
            node.keys[i] = succ
            self._delete(node.children[i + 1], succ)
        # Si ambos tienen pocas llaves, fusionamos y borramos ahi.
        else:
            self._merge(node, i)
            self._delete(node.children[i], key)

    def _get_predecessor(self, node, i):
        # El predecesor es la llave mas grande del subarbol izquierdo.
        current = node.children[i]
        while not current.leaf:
            current = current.children[-1]
        return current.keys[-1]

    def _get_successor(self, node, i):
        # El sucesor es la llave mas pequena del subarbol derecho.
        current = node.children[i + 1]
        while not current.leaf:
            current = current.children[0]
        return current.keys[0]

    def _fill(self, node, i):
        # Objetivo: que child[i] tenga al menos t llaves antes de descender.
        t = self.t
        # Preferimos prestar de hermano izquierdo por costo simple.
        if i > 0 and len(node.children[i - 1].keys) >= t:
            self._borrow_from_prev(node, i)
        # Si no se puede por izquierda, intentamos derecha.
        elif i < len(node.children) - 1 and len(node.children[i + 1].keys) >= t:
            self._borrow_from_next(node, i)
        # Si ninguno puede prestar, toca fusionar.
        else:
            if i < len(node.keys):
                self._merge(node, i)
            else:
                self._merge(node, i - 1)

    def _borrow_from_prev(self, node, i):
        # Mueve una llave desde el hermano izquierdo via padre.
        child = node.children[i]
        sibling = node.children[i - 1]

        child.keys.insert(0, node.keys[i - 1])
        # Si no es hoja, tambien mueve un hijo para mantener estructura.
        if not child.leaf:
            child.children.insert(0, sibling.children.pop())

        node.keys[i - 1] = sibling.keys.pop()

    def _borrow_from_next(self, node, i):
        # Mueve una llave desde el hermano derecho via padre.
        child = node.children[i]
        sibling = node.children[i + 1]

        child.keys.append(node.keys[i])
        # Si no es hoja, tambien mueve un hijo para mantener estructura.
        if not child.leaf:
            child.children.append(sibling.children.pop(0))

        node.keys[i] = sibling.keys.pop(0)

    def _merge(self, node, i):
        # Une child[i], key[i] y child[i+1] en un solo nodo.
        child = node.children[i]
        sibling = node.children[i + 1]

        child.keys.append(node.keys.pop(i))  # Baja llave separadora del padre.
        child.keys.extend(sibling.keys)  # Agrega llaves del hermano.

        # Si son internos, tambien unimos sus hijos.
        if not child.leaf:
            child.children.extend(sibling.children)

        node.children.pop(i + 1)  # Quitamos referencia al hermano fusionado.

    # ----------------------
    # Recorridos y utilidades
    # ----------------------
    def traverse_in_order(self):
        # In-order en BTree da llaves en orden ascendente.
        result = []
        self._traverse_in_order(self.root, result)
        return result

    def _traverse_in_order(self, node, result):
        # Caso hoja: solo agregamos sus llaves.
        if node.leaf:
            result.extend(node.keys)
            return

        # Caso interno: hijo i, llave i, y al final ultimo hijo.
        for i, key in enumerate(node.keys):
            self._traverse_in_order(node.children[i], result)
            result.append(key)
        self._traverse_in_order(node.children[len(node.keys)], result)

    def traverse_level_order(self):
        # Este check deja el metodo robusto por si root fuera None.
        if self.root is None:
            return []

        queue = [self.root]  # Cola simple con lista para evitar imports.
        head = 0  # Puntero para no usar pop(0), que es mas costoso.
        result = []  # Acumulador del recorrido por niveles.

        while head < len(queue):
            node = queue[head]
            head += 1
            result.extend(node.keys)  # Agregamos llaves del nivel actual.
            if not node.leaf:
                queue.extend(node.children)  # Encolamos hijos para siguiente nivel.

        return result

    def update(self, old_value, new_value):
        # Actualizar se modela como delete + insert para mantener orden.
        if not self.contains(old_value):
            return False
        if old_value != new_value and self.contains(new_value):
            return False

        self.delete(old_value)
        self.insert(new_value)
        return True

    def print(self):
        # Imprimimos en in-order para ver los datos ordenados.
        print(self.traverse_in_order())


def main():
    """Ejemplo simple de uso."""

    tree = BTree(t=2)  # t=2 es el caso minimo comun y facil para estudiar.

    # Inserciones.
    for value in [10, 20, 5, 6, 12, 30, 7, 17]:
        tree.insert(value)

    # Impresion.
    tree.print()

    # Busqueda.
    print("12 existe:", tree.contains(12))

    # Actualizacion.
    tree.update(12, 13)

    # Eliminacion.
    tree.delete(20)

    # Recorridos.
    print("In-order:", tree.traverse_in_order())
    print("Level-order:", tree.traverse_level_order())


if __name__ == "__main__":
    main()