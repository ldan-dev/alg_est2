# Binary Search Tree


## Recorrido en profundidad (DFS: Depth-First Search)
Stack: recorrido en profundo (LIFO): llegamos a lo mas bajo (profundo)

Esta familia se sumerge lo más profundo posible en una rama antes de retroceder. Aquí es donde viven los tres recorridos clásicos que mencionas:

-    In-order (Izquierda, Raíz, Derecha): Se usa muchísimo porque, en un Árbol Binario de Búsqueda (BST), te devuelve los datos ordenados de menor a mayor.

-    Pre-order (Raíz, Izquierda, Derecha): Es útil para crear una copia exacta del árbol o para serializarlo (guardarlo en un archivo para luego reconstruirlo).

-    Post-order (Izquierda, Derecha, Raíz): Es ideal para eliminar el árbol de la memoria de forma segura, ya que procesa (o borra) a los hijos antes que a los padres.

```cpp
RECORRIDO EN PROFUNDIDAD (DFS)

// al recorrerlo en orden el bst nos da sus elementos en orden (menor a mayor)
inorder(node){ // node=root // empezamos por el root

    if(node!=null){
        inorder(node->left)
        print(node->value)
        inorder(node->right)
    }
}

// serializar (copiar) o guardar un arbol, como guardarlo en un txt, 
preorder(node){ // node=root // empezamos por el root

    if(node!=null){
        print(node->value) // 7, 5
        preorder(node->left) // 
        preorder(node->right) // 
    }
}

// para borrar el arbol (liberar memoria)
postorder(node){ // node=root // empezamos por el root
    if(node!=null){
        postorder(node->left) // 5 -> 1 -> | 
        postorder(node->right) // 1 -> 3
        print(node->value) // 3, 
    }
}


```

-----------------

## Recorrido en anchura (BFS Breadth-First Search)

Queue: recorrido en anchura (por niveles, desde abajo hasta arriba, encontrar la distancia más corta): aggarramos todos los elementos del nivel (desde arriba hasta abajo), la raiz, los hijos de la raiz, los primeros hijos de sus hijos

Explora el árbol de forma horizontal: visita todos los nodos a distancia 1 de la raíz, luego todos los de distancia 2, y así sucesivamente.
Dado que explora el espacio nivel por nivel, su superpoder es encontrar la distancia más corta o procesar relaciones de cercanía
- Rutas más cortas (Pathfinding): En el desarrollo de videojuegos, si necesitas programar a un enemigo para que persiga al jugador en un mapa cuadriculado, BFS es el algoritmo base para encontrar el camino con la menor cantidad de pasos posibles hacia el objetivo.

- Análisis de Redes (Ciencia de Datos): Imagina una red social estructurada como un grafo o árbol. El nivel 1 son tus amigos directos, el nivel 2 son los amigos de tus amigos, etc. BFS se usa para construir sistemas de recomendación ("Personas que quizás conozcas") explorando primero los círculos más cercanos.

- Resolución de Puzzles y Árboles de Decisión en IA: Cuando un agente de inteligencia artificial explora un árbol de estados posibles (por ejemplo, calculando las próximas jugadas para resolver un cubo de Rubik o ganar un juego), BFS garantiza encontrar la solución ganadora que requiere el menor número de movimientos, ya que evalúa todos los escenarios de un movimiento antes de evaluar los de dos movimientos.

- Búsqueda P2P (Peer-to-Peer): En redes como BitTorrent, para encontrar un archivo, tu computadora pregunta primero a sus vecinos inmediatos (Nivel 1), luego a los vecinos de sus vecinos (Nivel 2), evitando saturar la red buscando al azar.


### Ciclico con Queue
```cpp
queue<Node> q
q.push(node) // node = root

while(!q.empty()){
    current = q.front //retornar el 1er elemento  //
    //q.pop() // eliminar 1er elemento
    print(current->value)

    if current->left != null    
        q.push(current->left)

    if current->right != null   
        q.push(current->right)
}

tarea:
cambiar el while para hacer recursivo el algoritmo (de ciclo a algoritmo, ya no se define una cola por nosotros, la cola esta implicita en la recursividad)

```

Siguiendo el queue:
7
![alt text](image.png)

------
<!-- 16-02-26 -->
### En anchura recursivo
```cpp
// recorrer por niveles
bfs_anchura(){
    res = [] //elmentos
    altura = _altura(root)

    for nivel in range(1, altura + 1)
        if nodo == null
            _visitar_nivel(root, nivel, res) 

    return resultado
}

// calcular la altura del arbol
_altura(nodo){
    if nodo == null:
        return 0
    
    return 1 + max(
        _altura(nodo.izq), _altura(nodo.der)
    )

}
_visitar_nivel(nodo, niel, res){
    if nodo == null:
        return
    if nivel == 1:
        res.push(nodo.valor) //append
    else:
        _visitar_nivel(nodo.izq, nivel-1, res)
        _visitar_nivel(nodo.der, nivel-1, res)
}

```

----------

## Recorrer in_order
COn cola, si es nulo lo borro de mi pila
