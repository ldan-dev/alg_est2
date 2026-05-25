"""
LEONARDO DANIEL AVIÑA NERI
Fecha: 06/05/2026 (dd/mm/aaaa)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
Email: ld.avinaneri@ugto.mx

Implementacion de Cola de Prioridad desde cero usando un heap binario.
Sin librerias externas.
"""


class PriorityQueue:
    """Cola de prioridad minima. Valores menores = mayor prioridad."""
    
    def __init__(self):
        """Inicializa la cola vacia."""
        self.heap = []
    
    def _parent(self: 'PriorityQueue', index: int) -> int:
        """Obtiene el indice del nodo padre."""
        return (index - 1) // 2
    
    def _left_child(self: 'PriorityQueue', index: int) -> int:
        """Obtiene el indice del hijo izquierdo."""
        return 2 * index + 1
    
    def _right_child(self: 'PriorityQueue', index: int) -> int:
        """Obtiene el indice del hijo derecho."""
        return 2 * index + 2
    
    def _swap(self: 'PriorityQueue', i: int, j: int) -> None:
        """Intercambia dos elementos en el heap."""
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]
    
    def _bubble_up(self: 'PriorityQueue', index: int) -> None:
        """Sube un elemento para mantener la propiedad del heap."""
        while index > 0:
            parent_index = self._parent(index)
            # Si el padre tiene mayor prioridad, intercambiar
            if self.heap[parent_index][0] > self.heap[index][0]:
                self._swap(parent_index, index)
                index = parent_index
            else:
                break
    
    def _bubble_down(self: 'PriorityQueue', index: int) -> None:
        """Baja un elemento para mantener la propiedad del heap."""
        while True:
            smallest = index
            left = self._left_child(index)
            right = self._right_child(index)
            
            # Comparar con hijo izquierdo
            if left < len(self.heap) and self.heap[left][0] < self.heap[smallest][0]:
                smallest = left
            
            # Comparar con hijo derecho
            if right < len(self.heap) and self.heap[right][0] < self.heap[smallest][0]:
                smallest = right
            
            # Si el menor no es el actual, intercambiar y continuar
            if smallest != index:
                self._swap(index, smallest)
                index = smallest
            else:
                break
    
    def push(self: 'PriorityQueue', item, priority: float) -> None:
        """Agrega un elemento a la cola con su prioridad."""
        self.heap.append((priority, item))
        self._bubble_up(len(self.heap) - 1)
    
    def pop(self: 'PriorityQueue'):
        """Extrae y retorna el elemento con mayor prioridad."""
        if len(self.heap) == 0:
            raise IndexError("pop desde cola vacia")
        
        result = self.heap[0][1]
        self.heap[0] = self.heap[-1]
        self.heap.pop()
        
        if len(self.heap) > 0:
            self._bubble_down(0)
        
        return result
    
    def peek(self: 'PriorityQueue'):
        """Retorna el elemento de mayor prioridad sin extraerlo."""
        if len(self.heap) == 0:
            raise IndexError("peek desde cola vacia")
        return self.heap[0][1]
    
    def is_empty(self: 'PriorityQueue') -> bool:
        """Retorna True si la cola esta vacia."""
        return len(self.heap) == 0
    
    def size(self: 'PriorityQueue') -> int:
        """Retorna la cantidad de elementos en la cola."""
        return len(self.heap)
    
    def __len__(self: 'PriorityQueue') -> int:
        """Permite usar len() en la cola."""
        return len(self.heap)
    
    def __bool__(self: 'PriorityQueue') -> bool:
        """Permite evaluar la cola como booleano."""
        return len(self.heap) > 0
    
    def __repr__(self: 'PriorityQueue') -> str:
        """Representacion en texto de la cola."""
        return f"PriorityQueue({self.heap})"
