"""
LEONARDO DANIEL AVIÑA NERI
Fecha: 24/03/2026  (dd/mm/aaaa)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
Email: ld.avinaneri@ugto.mx
UDA: Algoritmos y Estructuras de Datos 2
DESCRIPTION: Implementación de un B-Tree (árbol B) de orden t.
              Incluye las operaciones: búsqueda, inserción,
              actualización y eliminación.
"""


class BTreeNode:
    """Nodo de un B-Tree de orden t (grado mínimo t)."""

    def __init__(self, is_leaf: bool = True):
        """
        Inicializa un nodo del B-Tree.

        Args:
            is_leaf: Indica si el nodo es una hoja (True) o nodo interno (False).
        """
        self.keys: list = []          # Lista de claves almacenadas en el nodo
        self.children: list = []      # Lista de hijos (nodos BTreeNode)
        self.is_leaf: bool = is_leaf  # True si es hoja, False si es nodo interno


class BTree:
    """
    B-Tree de grado mínimo t.

    Propiedades:
      - Cada nodo (excepto raíz) tiene al menos t-1 claves y t hijos.
      - Cada nodo tiene a lo más 2t-1 claves y 2t hijos.
      - Todos los nodos hoja están al mismo nivel.
      - Las claves dentro de cada nodo están ordenadas ascendentemente.
    """

    def __init__(self, t: int = 2):
        """
        Inicializa el B-Tree.

        Args:
            t: Grado mínimo del árbol (t >= 2).
               Con t=2 se obtiene un árbol 2-3-4.
        """
        self.root: BTreeNode = BTreeNode(is_leaf=True)  # Raíz inicial vacía
        self.t: int = t  # Grado mínimo

    # ---------------------------------------------------------------
    # BÚSQUEDA
    # ---------------------------------------------------------------
    def search(self, key, node: BTreeNode = None):
        """
        Busca una clave en el árbol.

        Complejidad temporal: O(log n)
        Complejidad espacial: O(log n) por recursión en la pila de llamadas.

        Args:
            key: Clave a buscar.
            node: Nodo desde el que comienza la búsqueda (por defecto la raíz).

        Returns:
            Tupla (nodo, índice) si se encuentra; None en caso contrario.
        """
        if node is None:
            node = self.root

        i = 0
        # Avanza el índice mientras la clave sea mayor que la actual
        while i < len(node.keys) and key > node.keys[i]:
            i += 1

        # Clave encontrada en este nodo
        if i < len(node.keys) and key == node.keys[i]:
            return (node, i)

        # Si es hoja y no se encontró, la clave no existe
        if node.is_leaf:
            return None

        # Desciende al hijo correspondiente
        return self.search(key, node.children[i])

    # ---------------------------------------------------------------
    # INSERCIÓN
    # ---------------------------------------------------------------
    def insert(self, key) -> None:
        """
        Inserta una clave en el árbol.

        Complejidad temporal: O(log n)

        Args:
            key: Clave a insertar.
        """
        root = self.root

        # Si la raíz está llena (2t-1 claves), se debe dividir antes de insertar
        if len(root.keys) == 2 * self.t - 1:
            new_root = BTreeNode(is_leaf=False)
            new_root.children.append(self.root)  # La raíz vieja se vuelve hijo
            self._split_child(new_root, 0)        # División del hijo lleno
            self.root = new_root                   # Actualiza la raíz

        # Inserta en el árbol que no está lleno
        self._insert_non_full(self.root, key)

    def _insert_non_full(self, node: BTreeNode, key) -> None:
        """
        Inserta en un nodo garantizado como no lleno.

        Args:
            node: Nodo destino.
            key: Clave a insertar.
        """
        i = len(node.keys) - 1  # Empieza desde la última clave

        if node.is_leaf:
            # Desplaza claves mayores hacia la derecha e inserta
            node.keys.append(None)  # Espacio extra
            while i >= 0 and key < node.keys[i]:
                node.keys[i + 1] = node.keys[i]
                i -= 1
            node.keys[i + 1] = key
        else:
            # Encuentra el hijo apropiado
            while i >= 0 and key < node.keys[i]:
                i -= 1
            i += 1

            # Si el hijo está lleno, divídelo primero
            if len(node.children[i].keys) == 2 * self.t - 1:
                self._split_child(node, i)
                # Decide en cuál de los dos hijos resultantes insertar
                if key > node.keys[i]:
                    i += 1

            self._insert_non_full(node.children[i], key)

    def _split_child(self, parent: BTreeNode, i: int) -> None:
        """
        Divide el hijo i del nodo padre que está lleno (2t-1 claves).
        La clave mediana sube al padre y el hijo se parte en dos.

        Args:
            parent: Nodo padre.
            i: Índice del hijo a dividir.
        """
        t = self.t
        full_child = parent.children[i]

        # Crea nuevo nodo con las claves de la mitad derecha del hijo lleno
        new_child = BTreeNode(is_leaf=full_child.is_leaf)
        median_index = t - 1  # Índice de la clave mediana

        # La clave mediana sube al padre
        parent.keys.insert(i, full_child.keys[median_index])
        parent.children.insert(i + 1, new_child)

        # Divide las claves: derecha al nuevo hijo
        new_child.keys = full_child.keys[t:]         # Mitad derecha
        full_child.keys = full_child.keys[:t - 1]    # Mitad izquierda

        # Si no es hoja, también mueve los hijos correspondientes
        if not full_child.is_leaf:
            new_child.children = full_child.children[t:]
            full_child.children = full_child.children[:t]

    # ---------------------------------------------------------------
    # ACTUALIZACIÓN
    # ---------------------------------------------------------------
    def update(self, old_key, new_key) -> bool:
        """
        Actualiza una clave existente por una nueva.
        Equivale a eliminar la clave antigua e insertar la nueva.

        Complejidad temporal: O(log n)

        Args:
            old_key: Clave a reemplazar.
            new_key: Nueva clave.

        Returns:
            True si la clave fue encontrada y actualizada; False en caso contrario.
        """
        if self.search(old_key) is None:
            return False  # Clave no existe

        self.delete(old_key)
        self.insert(new_key)
        return True

    # ---------------------------------------------------------------
    # ELIMINACIÓN
    # ---------------------------------------------------------------
    def delete(self, key) -> bool:
        """
        Elimina una clave del árbol.

        Complejidad temporal: O(log n)

        Args:
            key: Clave a eliminar.

        Returns:
            True si se eliminó correctamente; False si no se encontró.
        """
        if self.search(key) is None:
            return False  # Clave no existe

        self._delete(self.root, key)

        # Si la raíz quedó vacía y tiene un hijo, ese hijo es la nueva raíz
        if len(self.root.keys) == 0 and not self.root.is_leaf:
            self.root = self.root.children[0]

        return True

    def _delete(self, node: BTreeNode, key) -> None:
        """
        Eliminación recursiva de una clave en el subárbol con raíz en node.

        Args:
            node: Nodo actual.
            key: Clave a eliminar.
        """
        t = self.t
        i = 0
        while i < len(node.keys) and key > node.keys[i]:
            i += 1

        # CASO 1: La clave está en este nodo
        if i < len(node.keys) and key == node.keys[i]:
            if node.is_leaf:
                # Caso 1a: El nodo es hoja → elimina directamente
                node.keys.pop(i)
            else:
                # Caso 1b/1c: El nodo es interno
                left_child = node.children[i]
                right_child = node.children[i + 1]

                if len(left_child.keys) >= t:
                    # Caso 1b: El hijo izquierdo tiene suficientes claves
                    # Reemplaza con el predecesor en orden (máximo del subárbol izquierdo)
                    predecessor = self._get_max(left_child)
                    node.keys[i] = predecessor
                    self._delete(left_child, predecessor)

                elif len(right_child.keys) >= t:
                    # Caso 1c: El hijo derecho tiene suficientes claves
                    # Reemplaza con el sucesor en orden (mínimo del subárbol derecho)
                    successor = self._get_min(right_child)
                    node.keys[i] = successor
                    self._delete(right_child, successor)

                else:
                    # Caso 1d: Ambos hijos tienen t-1 claves → fusiona
                    self._merge(node, i)
                    self._delete(left_child, key)

        else:
            # CASO 2: La clave no está en este nodo → desciende al hijo apropiado
            if node.is_leaf:
                return  # Clave no existe (no debería llegar aquí tras search)

            # Asegura que el hijo tenga al menos t claves antes de descender
            if len(node.children[i].keys) < t:
                self._fill(node, i)
                # Recalcula i porque _fill puede cambiar la estructura
                i = 0
                while i < len(node.keys) and key > node.keys[i]:
                    i += 1

            self._delete(node.children[i], key)

    def _get_max(self, node: BTreeNode):
        """Retorna la clave máxima del subárbol."""
        while not node.is_leaf:
            node = node.children[-1]
        return node.keys[-1]

    def _get_min(self, node: BTreeNode):
        """Retorna la clave mínima del subárbol."""
        while not node.is_leaf:
            node = node.children[0]
        return node.keys[0]

    def _merge(self, parent: BTreeNode, i: int) -> None:
        """
        Fusiona el hijo i y el hijo i+1 del padre, bajando la clave i del padre.

        Args:
            parent: Nodo padre.
            i: Índice de la clave del padre que baja.
        """
        left = parent.children[i]
        right = parent.children[i + 1]

        # Mueve la clave del padre al hijo izquierdo
        left.keys.append(parent.keys.pop(i))

        # Copia claves y hijos del hijo derecho al izquierdo
        left.keys.extend(right.keys)
        left.children.extend(right.children)

        # Elimina el hijo derecho del padre
        parent.children.pop(i + 1)

    def _fill(self, parent: BTreeNode, i: int) -> None:
        """
        Garantiza que parent.children[i] tenga al menos t claves
        antes de descender a él durante la eliminación.

        Estrategia: intentar préstamo del hermano izquierdo o derecho;
        si ninguno presta, fusiona.

        Args:
            parent: Nodo padre.
            i: Índice del hijo que necesita llenarse.
        """
        t = self.t

        if i > 0 and len(parent.children[i - 1].keys) >= t:
            # Pide prestado al hermano izquierdo
            self._borrow_from_left(parent, i)
        elif i < len(parent.children) - 1 and len(parent.children[i + 1].keys) >= t:
            # Pide prestado al hermano derecho
            self._borrow_from_right(parent, i)
        else:
            # Fusiona con algún hermano
            if i < len(parent.children) - 1:
                self._merge(parent, i)
            else:
                self._merge(parent, i - 1)

    def _borrow_from_left(self, parent: BTreeNode, i: int) -> None:
        """Préstamo de clave del hermano izquierdo."""
        child = parent.children[i]
        left_sibling = parent.children[i - 1]

        # La clave del padre baja al hijo; la última clave del hermano sube al padre
        child.keys.insert(0, parent.keys[i - 1])
        parent.keys[i - 1] = left_sibling.keys.pop()

        # Si no es hoja, también mueve el último hijo del hermano
        if not child.is_leaf:
            child.children.insert(0, left_sibling.children.pop())

    def _borrow_from_right(self, parent: BTreeNode, i: int) -> None:
        """Préstamo de clave del hermano derecho."""
        child = parent.children[i]
        right_sibling = parent.children[i + 1]

        # La clave del padre baja al hijo; la primera clave del hermano sube al padre
        child.keys.append(parent.keys[i])
        parent.keys[i] = right_sibling.keys.pop(0)

        # Si no es hoja, también mueve el primer hijo del hermano
        if not child.is_leaf:
            child.children.append(right_sibling.children.pop(0))

    # ---------------------------------------------------------------
    # UTILIDADES
    # ---------------------------------------------------------------
    def inorder(self) -> list:
        """
        Recorrido en orden ascendente del árbol.

        Returns:
            Lista de claves en orden ascendente.
        """
        result = []
        self._inorder_helper(self.root, result)
        return result

    def _inorder_helper(self, node: BTreeNode, result: list) -> None:
        """Auxiliar recursivo para el recorrido en orden."""
        for i, key in enumerate(node.keys):
            if not node.is_leaf:
                self._inorder_helper(node.children[i], result)
            result.append(key)
        if not node.is_leaf:
            self._inorder_helper(node.children[-1], result)

    def display(self, node: BTreeNode = None, level: int = 0) -> None:
        """
        Imprime el árbol por niveles (vista de árbol).

        Args:
            node: Nodo raíz del subárbol a imprimir.
            level: Nivel actual del árbol (0 = raíz).
        """
        if node is None:
            node = self.root

        indent = "    " * level
        print(f"{indent}Nivel {level}: {node.keys}")

        for child in node.children:
            self.display(child, level + 1)