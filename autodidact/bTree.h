/*
LEONARDO DANIEL AVINA NERI
Date: 20/03/2026 (DD/MM/YYYY)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
E-mail: ld.avinaneri@ugto.mx
UDA: ALGORITMOS Y ESTRUCTURAS DE DATOS II
DESCRIPTION:
B Tree
*/

#ifndef BTREE_H
#define BTREE_H

#include <vector>
#include <string>
#include <iostream>

/*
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
*/

// Clase nodo del Arbol B declarada fuera de la clase BTree.
template <typename T>
class Node {
public:
    bool isLeaf;                    // Indica si el nodo es hoja.
    std::vector<T> keys;            // Llaves del nodo.
    std::vector<Node<T>*> children; // Hijos del nodo.

    // Constructor del nodo.
    Node(bool leaf) : isLeaf(leaf) {}
};

template <typename T>
class BTree {
private:
    Node<T>* root; // Raiz del arbol.
    int minDegree; // Grado minimo t (t >= 2).

private:
    // Regresa cantidad de llaves del nodo como entero.
    int keyCount(const Node<T>* node) const {
        return static_cast<int>(node->keys.size());
    }

    // Regresa true si el nodo esta lleno.
    bool isFull(const Node<T>* node) const {
        return keyCount(node) == 2 * minDegree - 1;
    }

    // Compara igualdad usando solo operador <.
    bool isEqual(const T& a, const T& b) const {
        return !(a < b) && !(b < a);
    }

    // Busca la posicion donde va una llave dentro de un nodo.
    int findKeyPosition(const Node<T>* node, const T& key) const {
        int i = 0; // Iniciamos al principio de llaves.
        int n = keyCount(node); // Total de llaves en el nodo.

        while (i < n && node->keys[i] < key) {
            ++i; // Avanzamos mientras llave actual sea menor.
        }

        return i; // Primera posicion >= key.
    }

    // Libera memoria de forma recursiva.
    void destroyRecursive(Node<T>* node) {
        if (node == nullptr) {
            return; // Caso base.
        }

        if (!node->isLeaf) {
            for (int i = 0; i < static_cast<int>(node->children.size()); ++i) {
                destroyRecursive(node->children[i]); // Liberamos cada hijo.
            }
        }

        delete node; // Liberamos nodo actual.
    }

    // Divide un hijo lleno en dos nodos.
    void splitChild(Node<T>* parent, int childIndex) {
        Node<T>* fullChild = parent->children[childIndex];     // Hijo lleno.
        Node<T>* sibling = new Node<T>(fullChild->isLeaf);     // Nuevo hermano derecho.

        T median = fullChild->keys[minDegree - 1];             // Llave media para subir.

        for (int i = minDegree; i < keyCount(fullChild); ++i) {
            sibling->keys.push_back(fullChild->keys[i]);        // Copiamos llaves derechas.
        }

        fullChild->keys.resize(minDegree - 1);                  // Dejamos llaves izquierdas.

        if (!fullChild->isLeaf) {
            for (int i = minDegree; i < static_cast<int>(fullChild->children.size()); ++i) {
                sibling->children.push_back(fullChild->children[i]); // Copiamos hijos derechos.
            }
            fullChild->children.resize(minDegree); // Conservamos hijos izquierdos.
        }

        parent->children.insert(parent->children.begin() + childIndex + 1, sibling); // Insertamos hermano.
        parent->keys.insert(parent->keys.begin() + childIndex, median);               // Subimos la llave media.
    }

    // Inserta en nodo no lleno de forma recursiva.
    bool insertNonFullRecursive(Node<T>* node, const T& key) {
        int index = findKeyPosition(node, key); // Posicion local.

        if (node->isLeaf) {
            if (index < keyCount(node) && isEqual(node->keys[index], key)) {
                return false; // No permitimos duplicados.
            }
            node->keys.insert(node->keys.begin() + index, key); // Insercion en hoja.
            return true;
        }

        if (index < keyCount(node) && isEqual(node->keys[index], key)) {
            return false; // No permitimos duplicados.
        }

        if (isFull(node->children[index])) {
            splitChild(node, index); // Partimos hijo lleno antes de bajar.

            if (isEqual(node->keys[index], key)) {
                return false; // Si coincide con media, es duplicado.
            }

            if (node->keys[index] < key) {
                ++index; // Bajamos al lado correcto.
            }
        }

        return insertNonFullRecursive(node->children[index], key); // Seguimos bajando.
    }

    // Busca recursivamente una llave desde un nodo.
    bool containsRecursiveNode(const Node<T>* node, const T& key) const {
        if (node == nullptr) {
            return false; // Caso base.
        }

        int index = findKeyPosition(node, key); // Posicion probable.

        if (index < keyCount(node) && isEqual(node->keys[index], key)) {
            return true; // Encontrada.
        }

        if (node->isLeaf) {
            return false; // Ya no hay mas hijos.
        }

        return containsRecursiveNode(node->children[index], key); // Bajamos al hijo.
    }

    // Regresa posicion donde deberia estar key en node->keys.
    int findKeyIndexForRemove(const Node<T>* node, const T& key) const {
        int idx = 0; // Iniciamos al principio.
        int n = keyCount(node); // Total de llaves.

        while (idx < n && node->keys[idx] < key) {
            ++idx; // Avanzamos mientras llave actual sea menor.
        }

        return idx; // Primera posicion >= key.
    }

    // Obtiene predecesor inmediato (maximo del subarbol izquierdo).
    T getPredecessor(Node<T>* node, int keyIndex) const {
        Node<T>* current = node->children[keyIndex]; // Hijo izquierdo.
        while (!current->isLeaf) {
            current = current->children.back(); // Bajamos al ultimo hijo.
        }
        return current->keys.back(); // Ultima llave.
    }

    // Obtiene sucesor inmediato (minimo del subarbol derecho).
    T getSuccessor(Node<T>* node, int keyIndex) const {
        Node<T>* current = node->children[keyIndex + 1]; // Hijo derecho.
        while (!current->isLeaf) {
            current = current->children.front(); // Bajamos al primer hijo.
        }
        return current->keys.front(); // Primera llave.
    }

    // Fusiona dos hijos contiguos del nodo padre.
    void mergeChildren(Node<T>* node, int index) {
        Node<T>* leftChild = node->children[index];       // Hijo izquierdo.
        Node<T>* rightChild = node->children[index + 1];  // Hijo derecho.

        leftChild->keys.push_back(node->keys[index]); // Bajamos llave del padre.

        for (int i = 0; i < keyCount(rightChild); ++i) {
            leftChild->keys.push_back(rightChild->keys[i]); // Copiamos llaves del derecho.
        }

        if (!leftChild->isLeaf) {
            for (int i = 0; i < static_cast<int>(rightChild->children.size()); ++i) {
                leftChild->children.push_back(rightChild->children[i]); // Copiamos hijos.
            }
        }

        node->keys.erase(node->keys.begin() + index);             // Quitamos llave del padre.
        node->children.erase(node->children.begin() + index + 1); // Quitamos hijo derecho.

        delete rightChild; // Liberamos nodo fusionado.
    }

    // Pide una llave al hermano izquierdo.
    void borrowFromPrev(Node<T>* node, int index) {
        Node<T>* child = node->children[index];       // Hijo con pocas llaves.
        Node<T>* sibling = node->children[index - 1]; // Hermano izquierdo.

        child->keys.insert(child->keys.begin(), node->keys[index - 1]); // Baja llave del padre.

        if (!child->isLeaf) {
            child->children.insert(child->children.begin(), sibling->children.back()); // Mueve ultimo hijo.
            sibling->children.pop_back();                                               // Ajusta hermano.
        }

        node->keys[index - 1] = sibling->keys.back(); // Sube llave del hermano al padre.
        sibling->keys.pop_back();                     // Ajusta hermano.
    }

    // Pide una llave al hermano derecho.
    void borrowFromNext(Node<T>* node, int index) {
        Node<T>* child = node->children[index];       // Hijo con pocas llaves.
        Node<T>* sibling = node->children[index + 1]; // Hermano derecho.

        child->keys.push_back(node->keys[index]); // Baja llave del padre.

        if (!child->isLeaf) {
            child->children.push_back(sibling->children.front()); // Mueve primer hijo.
            sibling->children.erase(sibling->children.begin());   // Ajusta hermano.
        }

        node->keys[index] = sibling->keys.front(); // Sube llave al padre.
        sibling->keys.erase(sibling->keys.begin()); // Ajusta hermano.
    }

    // Garantiza que el hijo tenga al menos t llaves antes de bajar.
    void fillChild(Node<T>* node, int index) {
        if (index > 0 && keyCount(node->children[index - 1]) >= minDegree) {
            borrowFromPrev(node, index); // Toma del hermano izquierdo.
            return;
        }

        if (index < keyCount(node) && keyCount(node->children[index + 1]) >= minDegree) {
            borrowFromNext(node, index); // Toma del hermano derecho.
            return;
        }

        if (index < keyCount(node)) {
            mergeChildren(node, index); // Fusiona con derecho.
        } else {
            mergeChildren(node, index - 1); // Fusiona con izquierdo.
        }
    }

    // Elimina key de un nodo hoja.
    void removeFromLeaf(Node<T>* node, int keyIndex) {
        node->keys.erase(node->keys.begin() + keyIndex); // Borrado directo.
    }

    // Elimina key de un nodo interno.
    void removeFromInternal(Node<T>* node, int keyIndex) {
        T key = node->keys[keyIndex]; // Guardamos llave objetivo.

        if (keyCount(node->children[keyIndex]) >= minDegree) {
            T pred = getPredecessor(node, keyIndex); // Tomamos predecesor.
            node->keys[keyIndex] = pred;             // Reemplazamos.
            removeFromNode(node->children[keyIndex], pred); // Borramos predecesor.
            return;
        }

        if (keyCount(node->children[keyIndex + 1]) >= minDegree) {
            T succ = getSuccessor(node, keyIndex);         // Tomamos sucesor.
            node->keys[keyIndex] = succ;                   // Reemplazamos.
            removeFromNode(node->children[keyIndex + 1], succ); // Borramos sucesor.
            return;
        }

        mergeChildren(node, keyIndex); // Fusionamos hijos.
        removeFromNode(node->children[keyIndex], key); // Borramos llave en fusion.
    }

    // Elimina key desde un nodo cualquiera.
    void removeFromNode(Node<T>* node, const T& key) {
        int idx = findKeyIndexForRemove(node, key); // Posicion donde esta o deberia estar.

        if (idx < keyCount(node) && isEqual(node->keys[idx], key)) {
            if (node->isLeaf) {
                removeFromLeaf(node, idx); // Caso hoja.
            } else {
                removeFromInternal(node, idx); // Caso interno.
            }
            return;
        }

        if (node->isLeaf) {
            return; // Si es hoja y no esta, termina.
        }

        bool inLastChild = (idx == keyCount(node)); // Indica si bajamos al ultimo hijo.

        if (keyCount(node->children[idx]) < minDegree) {
            fillChild(node, idx); // Rebalancea antes de bajar.
        }

        if (inLastChild && idx > keyCount(node)) {
            removeFromNode(node->children[idx - 1], key); // Ajuste despues de fusion.
        } else {
            removeFromNode(node->children[idx], key); // Bajada normal.
        }
    }

    // Recorrido in-order recursivo.
    void inOrderRecursiveNode(const Node<T>* node, std::vector<T>& out) const {
        if (node == nullptr) {
            return; // Caso base.
        }

        if (node->isLeaf) {
            for (int i = 0; i < keyCount(node); ++i) {
                out.push_back(node->keys[i]); // En hoja solo agregamos llaves.
            }
            return;
        }

        for (int i = 0; i < keyCount(node); ++i) {
            inOrderRecursiveNode(node->children[i], out); // Hijo izquierdo.
            out.push_back(node->keys[i]);                 // Llave.
        }

        inOrderRecursiveNode(node->children[keyCount(node)], out); // Ultimo hijo.
    }

    // Divide raiz si esta llena para simplificar la insercion.
    void splitRootIfNeeded() {
        if (root == nullptr || !isFull(root)) {
            return; // No hay trabajo.
        }

        Node<T>* newRoot = new Node<T>(false); // Nueva raiz interna.
        newRoot->children.push_back(root);     // Raiz vieja pasa a hija.
        splitChild(newRoot, 0);                // Se parte la raiz vieja.
        root = newRoot;                        // Actualizamos raiz.
    }

public:
    // Constructor principal.
    explicit BTree(int degree = 2) : root(nullptr), minDegree(degree) {
        if (minDegree < 2) {
            minDegree = 2; // Forzamos grado minimo valido.
        }
    }

    // Destructor.
    ~BTree() {
        destroyRecursive(root); // Liberamos memoria.
        root = nullptr;         // Evitamos puntero colgante.
    }

    // Evita copia accidental.
    BTree(const BTree&) = delete;

    // Evita asignacion accidental.
    BTree& operator=(const BTree&) = delete;

    // Indica si el arbol esta vacio.
    bool isEmpty() const {
        return root == nullptr;
    }

    // Busca una llave de forma recursiva.
    bool containsRecursive(const T& key) const {
        return containsRecursiveNode(root, key);
    }

    // Busca una llave de forma iterativa.
    bool containsIterative(const T& key) const {
        const Node<T>* current = root; // Iniciamos en raiz.

        while (current != nullptr) {
            int index = findKeyPosition(current, key); // Posicion local.

            if (index < keyCount(current) && isEqual(current->keys[index], key)) {
                return true; // Encontrada.
            }

            if (current->isLeaf) {
                return false; // No encontrada y no hay mas hijos.
            }

            current = current->children[index]; // Bajamos al hijo correcto.
        }

        return false;
    }

    // Inserta una llave de forma recursiva.
    bool insertRecursive(const T& key) {
        if (root == nullptr) {
            root = new Node<T>(true); // Creamos raiz hoja.
            root->keys.push_back(key); // Insertamos primera llave.
            return true;
        }

        if (containsRecursive(key)) {
            return false; // No permitimos duplicados.
        }

        splitRootIfNeeded(); // Divide raiz si hace falta.
        return insertNonFullRecursive(root, key); // Inserta en nodo no lleno.
    }

    // Inserta una llave de forma iterativa.
    bool insertIterative(const T& key) {
        if (root == nullptr) {
            root = new Node<T>(true); // Creamos raiz hoja.
            root->keys.push_back(key); // Insertamos primera llave.
            return true;
        }

        if (containsIterative(key)) {
            return false; // No permitimos duplicados.
        }

        splitRootIfNeeded(); // Divide raiz si hace falta.

        Node<T>* current = root; // Comenzamos en raiz.

        while (!current->isLeaf) {
            int index = findKeyPosition(current, key); // Posicion para bajar.

            if (isFull(current->children[index])) {
                splitChild(current, index); // Partimos hijo lleno.
                if (current->keys[index] < key) {
                    ++index; // Ajustamos lado de bajada.
                }
            }

            current = current->children[index]; // Bajamos un nivel.
        }

        int index = findKeyPosition(current, key); // Posicion final en hoja.
        current->keys.insert(current->keys.begin() + index, key); // Insercion.
        return true;
    }

    // Actualiza un valor: borra viejo e inserta nuevo (version recursiva).
    bool updateValueRecursive(const T& oldValue, const T& newValue) {
        if (!containsRecursive(oldValue)) {
            return false; // No existe valor viejo.
        }

        if (!isEqual(oldValue, newValue) && containsRecursive(newValue)) {
            return false; // Evita duplicado.
        }

        removeRecursive(oldValue); // Borramos viejo.
        insertRecursive(newValue); // Insertamos nuevo.
        return true;
    }

    // Actualiza un valor: borra viejo e inserta nuevo (version iterativa).
    bool updateValueIterative(const T& oldValue, const T& newValue) {
        if (!containsIterative(oldValue)) {
            return false; // No existe valor viejo.
        }

        if (!isEqual(oldValue, newValue) && containsIterative(newValue)) {
            return false; // Evita duplicado.
        }

        removeIterative(oldValue); // Borramos viejo.
        insertIterative(newValue); // Insertamos nuevo.
        return true;
    }

    // Elimina una llave (version recursiva).
    bool removeRecursive(const T& key) {
        if (root == nullptr || !containsRecursive(key)) {
            return false; // Arbol vacio o llave inexistente.
        }

        removeFromNode(root, key); // Ejecutamos borrado.

        if (root->keys.empty()) {
            Node<T>* oldRoot = root; // Guardamos raiz vieja.
            if (root->isLeaf) {
                root = nullptr; // Arbol queda vacio.
            } else {
                root = root->children.front(); // Sube el primer hijo.
            }
            delete oldRoot; // Liberamos raiz anterior.
        }

        return true;
    }

    // Elimina una llave (version iterativa simple).
    bool removeIterative(const T& key) {
        if (!containsIterative(key)) {
            return false; // No existe la llave.
        }
        return removeRecursive(key); // Reutilizamos logica de borrado.
    }

    // Recorrido in-order recursivo.
    std::vector<T> traverseInOrderRecursive() const {
        std::vector<T> out; // Resultado.
        inOrderRecursiveNode(root, out); // Llenamos resultado.
        return out;
    }

    // Recorrido in-order iterativo usando vector como pila.
    std::vector<T> traverseInOrderIterative() const {
        std::vector<T> out; // Resultado final.

        if (root == nullptr) {
            return out; // Caso vacio.
        }

        class Frame {
        public:
            const Node<T>* node; // Nodo actual.
            int state;           // Estado de visita.

            Frame(const Node<T>* n, int s) : node(n), state(s) {}
        };

        std::vector<Frame> stack; // Pila manual.
        stack.push_back(Frame(root, 0)); // Iniciamos en raiz.

        while (!stack.empty()) {
            Frame& frame = stack.back();        // Tope de pila.
            const Node<T>* node = frame.node;   // Nodo actual.
            int n = keyCount(node);             // Cantidad de llaves.

            if (node->isLeaf) {
                if (frame.state < n) {
                    out.push_back(node->keys[frame.state]); // Agregamos llave.
                    ++frame.state; // Avanzamos estado.
                } else {
                    stack.pop_back(); // Hoja terminada.
                }
                continue;
            }

            if (frame.state > 2 * n) {
                stack.pop_back(); // Nodo interno terminado.
                continue;
            }

            if (frame.state % 2 == 0) {
                int childIndex = frame.state / 2; // Toca hijo.
                ++frame.state; // Avanzamos estado.
                stack.push_back(Frame(node->children[childIndex], 0)); // Bajamos al hijo.
            } else {
                int keyIndex = frame.state / 2; // Toca llave.
                out.push_back(node->keys[keyIndex]); // Agregamos llave.
                ++frame.state; // Avanzamos estado.
            }
        }

        return out;
    }

    // Imprime llaves in-order por consola sin parametros.
    void print() {
        std::vector<T> values = traverseInOrderIterative(); // Obtenemos ordenado.

        std::cout << "["; // Apertura.

        for (int i = 0; i < static_cast<int>(values.size()); ++i) {
            std::cout << values[i]; // Escribimos valor.
            if (i + 1 < static_cast<int>(values.size())) {
                std::cout << ", "; // Separador.
            }
        }

        std::cout << "]" << '\n'; // Cierre y salto.
    }
};

#endif
