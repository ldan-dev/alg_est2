class BTreeNode:
    """nodo de un b-tree"""

    def __init__(self, is_leaf: bool = True):
        """crea un nodo hoja o interno"""
        self.keys: list = []          # claves del nodo
        self.children: list = []      # hijos del nodo
        self.is_leaf: bool = is_leaf  # indica si es hoja


class BTree:
        """b-tree de grado minimo t"""

    def __init__(self, t: int = 2):
        """inicializa el arbol con grado minimo t"""
        self.root: BTreeNode = BTreeNode(is_leaf=True)  # raiz inicial vacia
        self.t: int = t  # grado minimo


    def search(self, key, node: BTreeNode = None):
        """busca una clave y retorna (nodo, indice) o None"""
        if node is None:
            node = self.root

        i = 0
        # avanza mientras la clave sea mayor
        while i < len(node.keys) and key > node.keys[i]:
            i += 1

        # clave encontrada
        if i < len(node.keys) and key == node.keys[i]:
            return (node, i)

        # si es hoja, la clave no existe
        if node.is_leaf:
            return None

        # desciende al hijo correspondiente
        return self.search(key, node.children[i])


    def insert(self, key) -> None:
        """inserta una clave"""
        root = self.root

        # si la raiz esta llena, se divide antes de insertar
        if len(root.keys) == 2 * self.t - 1:
            new_root = BTreeNode(is_leaf=False)
            new_root.children.append(self.root)  # la raiz vieja se vuelve hijo
            self._split_child(new_root, 0)        # divide el hijo lleno
            self.root = new_root                   # actualiza la raiz

        # inserta en un arbol no lleno
        self._insert_non_full(self.root, key)

    def _insert_non_full(self, node: BTreeNode, key) -> None:
        """inserta en un nodo no lleno"""
        i = len(node.keys) - 1  # empieza desde la ultima clave

        if node.is_leaf:
            # desplaza claves mayores e inserta
            node.keys.append(None)  # espacio extra
            while i >= 0 and key < node.keys[i]:
                node.keys[i + 1] = node.keys[i]
                i -= 1
            node.keys[i + 1] = key
        else:
            # encuentra el hijo apropiado
            while i >= 0 and key < node.keys[i]:
                i -= 1
            i += 1

            # si el hijo esta lleno, dividelo primero
            if len(node.children[i].keys) == 2 * self.t - 1:
                self._split_child(node, i)
                # decide en cual hijo insertar
                if key > node.keys[i]:
                    i += 1

            self._insert_non_full(node.children[i], key)

    def _split_child(self, parent: BTreeNode, i: int) -> None:
        """divide un hijo lleno y sube la mediana al padre"""
        t = self.t
        full_child = parent.children[i]

        # crea el nuevo nodo con la mitad derecha
        new_child = BTreeNode(is_leaf=full_child.is_leaf)
        median_index = t - 1  # indice de la clave mediana

        # la clave mediana sube al padre
        parent.keys.insert(i, full_child.keys[median_index])
        parent.children.insert(i + 1, new_child)

        # divide las claves
        new_child.keys = full_child.keys[t:]         # mitad derecha
        full_child.keys = full_child.keys[:t - 1]    # mitad izquierda

        # si no es hoja, mueve hijos correspondientes
        if not full_child.is_leaf:
            new_child.children = full_child.children[t:]
            full_child.children = full_child.children[:t]


    def update(self, old_key, new_key) -> bool:
        """reemplaza una clave por otra"""
        if self.search(old_key) is None:
            return False  # clave no existe

        self.delete(old_key)
        self.insert(new_key)
        return True


    def delete(self, key) -> bool:
        """elimina una clave y retorna si se pudo"""
        if self.search(key) is None:
            return False  # clave no existe

        self._delete(self.root, key)

        # si la raiz queda vacia y tiene un hijo, ese hijo sera la nueva raiz
        if len(self.root.keys) == 0 and not self.root.is_leaf:
            self.root = self.root.children[0]

        return True

    def _delete(self, node: BTreeNode, key) -> None:
        """elimina una clave de forma recursiva"""
        t = self.t
        i = 0
        while i < len(node.keys) and key > node.keys[i]:
            i += 1

        # caso 1: la clave esta en este nodo
        if i < len(node.keys) and key == node.keys[i]:
            if node.is_leaf:
                # caso 1a: si es hoja, elimina directo
                node.keys.pop(i)
            else:
                # caso 1b/1c: nodo interno
                left_child = node.children[i]
                right_child = node.children[i + 1]

                if len(left_child.keys) >= t:
                    # caso 1b: toma predecesor del hijo izquierdo
                    predecessor = self._get_max(left_child)
                    node.keys[i] = predecessor
                    self._delete(left_child, predecessor)

                elif len(right_child.keys) >= t:
                    # caso 1c: toma sucesor del hijo derecho
                    successor = self._get_min(right_child)
                    node.keys[i] = successor
                    self._delete(right_child, successor)

                else:
                    # caso 1d: ambos hijos con t-1, fusiona
                    self._merge(node, i)
                    self._delete(left_child, key)

        else:
            # caso 2: la clave no esta aqui, desciende
            if node.is_leaf:
                return  # clave no existe

            # asegura al menos t claves antes de bajar
            if len(node.children[i].keys) < t:
                self._fill(node, i)
                # recalcula i porque _fill puede cambiar la estructura
                i = 0
                while i < len(node.keys) and key > node.keys[i]:
                    i += 1

            self._delete(node.children[i], key)

    def _get_max(self, node: BTreeNode):
        """retorna la clave maxima del subarbol"""
        while not node.is_leaf:
            node = node.children[-1]
        return node.keys[-1]

    def _get_min(self, node: BTreeNode):
        """retorna la clave minima del subarbol"""
        while not node.is_leaf:
            node = node.children[0]
        return node.keys[0]

    def _merge(self, parent: BTreeNode, i: int) -> None:
        """fusiona dos hijos consecutivos del padre"""
        left = parent.children[i]
        right = parent.children[i + 1]

        # mueve la clave del padre al hijo izquierdo
        left.keys.append(parent.keys.pop(i))

        # copia claves e hijos del derecho al izquierdo
        left.keys.extend(right.keys)
        left.children.extend(right.children)

        # elimina el hijo derecho del padre
        parent.children.pop(i + 1)

    def _fill(self, parent: BTreeNode, i: int) -> None:
        """asegura que el hijo i tenga al menos t claves"""
        t = self.t

        if i > 0 and len(parent.children[i - 1].keys) >= t:
            # pide prestado al hermano izquierdo
            self._borrow_from_left(parent, i)
        elif i < len(parent.children) - 1 and len(parent.children[i + 1].keys) >= t:
            # pide prestado al hermano derecho
            self._borrow_from_right(parent, i)
        else:
            # fusiona con algun hermano
            if i < len(parent.children) - 1:
                self._merge(parent, i)
            else:
                self._merge(parent, i - 1)

    def _borrow_from_left(self, parent: BTreeNode, i: int) -> None:
        """toma una clave del hermano izquierdo"""
        child = parent.children[i]
        left_sibling = parent.children[i - 1]

        # baja una clave del padre y sube una del hermano
        child.keys.insert(0, parent.keys[i - 1])
        parent.keys[i - 1] = left_sibling.keys.pop()

        # si no es hoja, mueve tambien un hijo
        if not child.is_leaf:
            child.children.insert(0, left_sibling.children.pop())

    def _borrow_from_right(self, parent: BTreeNode, i: int) -> None:
        """toma una clave del hermano derecho"""
        child = parent.children[i]
        right_sibling = parent.children[i + 1]

        # baja una clave del padre y sube una del hermano
        child.keys.append(parent.keys[i])
        parent.keys[i] = right_sibling.keys.pop(0)

        # si no es hoja, mueve tambien un hijo
        if not child.is_leaf:
            child.children.append(right_sibling.children.pop(0))


    def inorder(self) -> list:
        """retorna las claves en orden ascendente"""
        result = []
        self._inorder_helper(self.root, result)
        return result

    def _inorder_helper(self, node: BTreeNode, result: list) -> None:
        """auxiliar recursivo para inorder"""
        for i, key in enumerate(node.keys):
            if not node.is_leaf:
                self._inorder_helper(node.children[i], result)
            result.append(key)
        if not node.is_leaf:
            self._inorder_helper(node.children[-1], result)

    def display(self, node: BTreeNode = None, level: int = 0) -> None:
        """imprime el arbol por niveles"""
        if node is None:
            node = self.root

        indent = "    " * level
        print(f"{indent}Nivel {level}: {node.keys}")

        for child in node.children:
            self.display(child, level + 1)