Estructura Nodo:
    valor: Entero
    padre: Puntero a Nodo
    izquierdo: Puntero a Nodo
    derecho: Puntero a Nodo

Clase MonticuloBinario:
    Atributos:
        raiz: Puntero a Nodo (inicialmente Nulo)
        cola_insercion: Cola de Nodos (FIFO)

        Metodo Insertar(nuevo_valor):
    nuevo_nodo = Crear Nodo(valor = nuevo_valor, izq = Nulo, der = Nulo, padre = Nulo)

    Si raiz es Nulo:
        raiz = nuevo_nodo
        cola_insercion.encolar(nuevo_nodo)
        Retornar

    // 1. Encontrar el padre disponible (el primero con menos de 2 hijos)
    padre_objetivo = cola_insercion.ver_frente()
    nuevo_nodo.padre = padre_objetivo

    // 2. Conectar el nuevo nodo al padre
    Si padre_objetivo.izquierdo es Nulo:
        padre_objetivo.izquierdo = nuevo_nodo
    Sino:
        padre_objetivo.derecho = nuevo_nodo
        // Si ya tiene hijo derecho, este padre ya no puede recibir más hijos
        cola_insercion.desencolar()

    // 3. El nuevo nodo es ahora un candidato para recibir hijos
    cola_insercion.encolar(nuevo_nodo)

    // 4. Restaurar la propiedad de Max-Heap
    Flotar(nuevo_nodo)


Metodo Flotar(nodo):
Mientras nodo.padre != Nulo y nodo.valor > nodo.padre.valor:
    IntercambiarValores(nodo.valor, nodo.padre.valor)
    nodo = nodo.padre


Metodo ExtraerMaximo():
    Si raiz es Nulo: Retornar Error "Montículo vacío"

    valor_retorno = raiz.valor
    ultimo_nodo = cola_insercion.ver_final()

    // Caso especial: Solo hay un elemento
    Si ultimo_nodo == raiz:
        raiz = Nulo
        cola_insercion.limpiar()
        Retornar valor_retorno

    // 1. Reemplazar valor de raíz por el del último nodo
    raiz.valor = ultimo_nodo.valor

    // 2. Desconectar el último nodo de su padre
    padre_del_ultimo = ultimo_nodo.padre
    Si padre_del_ultimo.derecho == ultimo_nodo:
        padre_del_ultimo.derecho = Nulo
        // Al liberar el espacio derecho, el padre vuelve a estar disponible para hijos
        cola_insercion.añadir_al_frente(padre_del_ultimo)
    Sino:
        padre_del_ultimo.izquierdo = Nulo

    // 3. Eliminar el último nodo de la cola de inserción
    cola_insercion.eliminar_ultimo()

    // 4. Hundir la raíz para restaurar el orden
    Hundir(raiz)

    Retornar valor_retorno


Metodo Hundir(nodo_actual):
    Mientras (nodo_actual tiene al menos un hijo):
        hijo_mayor = nodo_actual.izquierdo
        
        // Determinar cuál es el hijo con mayor valor
        Si nodo_actual.derecho != Nulo y nodo_actual.derecho.valor > hijo_mayor.valor:
            hijo_mayor = nodo_actual.derecho

        // Si el padre ya es más grande que su hijo más fuerte, terminamos
        Si nodo_actual.valor >= hijo_mayor.valor:
            Romper ciclo

        // Si no, intercambiamos y seguimos bajando
        IntercambiarValores(nodo_actual.valor, hijo_mayor.valor)
        nodo_actual = hijo_mayor


```c

flotar:
1
void heapifUp(index){
    while(index > 0){
        int parent_idx = (index - 1) / 2;
        if(heap[index] > heap[parent_idx]){
            swap(heap[index], heap[parent_idx]);
            index = parent_idx;
        } else {
            break;
        }
    }
} 

```

# Proyecto: Algoritmos de Grafos - Dijkstra y A*

fecha de entrega: 28-05-2026

grafo como mapa (de ciudades), van a tener pesos ( distancia...)

interfaz grafica
escoger punto A (partida) y B (llegada)
dibujar el camino mas corto entre A y B

usar alg. de Dijkstra y A* (el usuario puede elegir cual usar)

priority queue para implementar ambos algoritmos (recorridos de arboles)

- vale 4 puntos
- A*
- dijstra
- GUI (patida, llegada, algoritmo)

evaluacion:
- examen 4
- proyecto 4
- practica arbol B: 2

entregable reporte y codigo