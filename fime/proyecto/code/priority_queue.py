"""
LEONARDO DANIEL AVIÑA NERI
Fecha: 06/05/2026 (dd/mm/aaaa)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
Email: ld.avinaneri@ugto.mx

Cola de Prioridad desde cero usando un heap binario
"""


class PriorityQueue:
    """Cola de prioridad minima. Valores menores = mayor prioridad."""
    
    def __init__(self):
        """Inicializa la cola vacia."""
        self.heap = []  # arreglo del heap binario: almacena tuplas (priority, item)
    
    def _parent(self, index: int) -> int:
        """Obtiene el indice del nodo padre. formula: (i-1)//2"""
        return (index - 1) // 2
    
    def _left_child(self, index: int) -> int:
        """Obtiene el indice del hijo izquierdo. formula: 2i+1"""
        return 2 * index + 1
    
    def _right_child(self, index: int) -> int:
        """Obtiene el indice del hijo derecho. formula: 2i+2"""
        return 2 * index + 2
    
    def _swap(self, i: int, j: int) -> None:
        """Intercambia dos elementos en el heap. O(1)"""
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]
    
    def _bubble_up(self, index: int) -> None:
        """Sube un elemento hasta mantener propiedad min-heap (padre ≤ hijo)"""
        while index > 0:
            parent_index = self._parent(index)
            # si padre es mayor (menos prioritario), intercambiar y seguir subiendo
            if self.heap[parent_index][0] > self.heap[index][0]:
                self._swap(parent_index, index)
                index = parent_index  # continuar desde la posicion del padre
            else:
                break  # heap válido, detener
    
    def _bubble_down(self, index: int) -> None:
        """Baja un elemento manteniendo propiedad min-heap (padre ≤ hijo)"""
        while True:
            smallest = index  # asumir que el actual es el menor
            left = self._left_child(index)
            right = self._right_child(index)
            
            # comparar con hijo izquierdo
            if left < len(self.heap) and self.heap[left][0] < self.heap[smallest][0]:
                smallest = left
            
            # comparar con hijo derecho
            if right < len(self.heap) and self.heap[right][0] < self.heap[smallest][0]:
                smallest = right
            
            # si encontramos un hijo menor, intercambiar y continuar bajando
            if smallest != index:
                self._swap(index, smallest)
                index = smallest  # bajar desde el hijo
            else:
                break  # heap válido, elemento en posición correcta
    
    def push(self, item, priority: float) -> None:
        """Agrega elemento a la cola. O(log n): append + bubble_up"""
        self.heap.append((priority, item))  # agregar al final (último nivel del árbol)
        self._bubble_up(len(self.heap) - 1)  # restaurar propiedad min-heap
    
    def pop(self):
        """Extrae elemento con mayor prioridad. O(log n): swap + bubble_down"""
        if len(self.heap) == 0:
            return None
        
        result = self.heap[0][1]  # guardar item de raíz (menor prioridad)
        self.heap[0] = self.heap[-1]  # mover último elemento a raíz
        self.heap.pop()  # eliminar último elemento
        
        if len(self.heap) > 0:
            self._bubble_down(0)  # restaurar propiedad min-heap desde raíz
        
        return result
    
    def peek(self):
        """Retorna elemento de máxima prioridad sin extraerlo. O(1)"""
        if len(self.heap) == 0:
            return None
        return self.heap[0][1]  # raíz es siempre el menor
    
    def is_empty(self) -> bool:
        """Retorna True si la cola está vacía"""
        return len(self.heap) == 0
    
    def size(self) -> int:
        """Retorna cantidad de elementos en la cola. O(1)"""
        return len(self.heap)
    
    def __len__(self) -> int:
        """Permite usar len(cola) directamente"""
        return len(self.heap)
    
    def __bool__(self) -> bool:
        """Permite evaluar 'if cola:' sin llamar is_empty()"""
        return len(self.heap) > 0
    
    def __repr__(self) -> str:
        """Representación en texto para debugging"""
        return f"PriorityQueue({self.heap})"
