"""
LEONARDO DANIEL AVIÑA NERI
Fecha: 06/05/2026 (dd/mm/aaaa)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
Email: ld.avinaneri@ugto.mx

DESCRIPTION: Priority Queue implementation from scratch using a min-heap
"""


class PriorityQueue:
    """
    Priority Queue implementation using a binary min-heap.
    No external libraries used - implemented from scratch.
    
    Supports:
    - push(item, priority): Add item with priority
    - pop(): Remove and return highest priority item
    - is_empty(): Check if queue is empty
    - size(): Get number of elements
    - peek(): View top element without removing
    """
    
    def __init__(self):
        """Initialize empty priority queue."""
        self.heap = []
    
    def _parent(self, index):
        """Get parent index."""
        return (index - 1) // 2
    
    def _left_child(self, index):
        """Get left child index."""
        return 2 * index + 1
    
    def _right_child(self, index):
        """Get right child index."""
        return 2 * index + 2
    
    def _swap(self, i, j):
        """Swap two elements in heap."""
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]
    
    def _bubble_up(self, index):
        """Move element up to maintain heap property."""
        while index > 0:
            parent_index = self._parent(index)
            # If parent has higher priority (higher value), keep it down
            if self.heap[parent_index][0] > self.heap[index][0]:
                self._swap(parent_index, index)
                index = parent_index
            else:
                break
    
    def _bubble_down(self, index):
        """Move element down to maintain heap property."""
        while True:
            smallest = index
            left = self._left_child(index)
            right = self._right_child(index)
            
            # Compare with left child
            if left < len(self.heap) and self.heap[left][0] < self.heap[smallest][0]:
                smallest = left
            
            # Compare with right child
            if right < len(self.heap) and self.heap[right][0] < self.heap[smallest][0]:
                smallest = right
            
            # If smallest is not current, swap and continue
            if smallest != index:
                self._swap(index, smallest)
                index = smallest
            else:
                break
    
    def push(self, item, priority):
        """
        Add item to queue with given priority.
        Lower priority values = higher priority (min-heap).
        
        Args:
            item: The element to add
            priority: Numeric priority value (lower = higher priority)
        """
        self.heap.append((priority, item))
        self._bubble_up(len(self.heap) - 1)
    
    def pop(self):
        """
        Remove and return the highest priority item.
        
        Returns:
            The item with lowest priority value
            
        Raises:
            IndexError: If queue is empty
        """
        if len(self.heap) == 0:
            raise IndexError("pop from empty priority queue")
        
        # Get root (highest priority)
        result = self.heap[0][1]
        
        # Move last element to root
        self.heap[0] = self.heap[-1]
        self.heap.pop()
        
        # Restore heap property if not empty
        if len(self.heap) > 0:
            self._bubble_down(0)
        
        return result
    
    def peek(self):
        """
        View the highest priority item without removing it.
        
        Returns:
            The item with lowest priority value
            
        Raises:
            IndexError: If queue is empty
        """
        if len(self.heap) == 0:
            raise IndexError("peek from empty priority queue")
        return self.heap[0][1]
    
    def is_empty(self):
        """Check if queue is empty."""
        return len(self.heap) == 0
    
    def size(self):
        """Return number of elements in queue."""
        return len(self.heap)
    
    def __len__(self):
        """Support len() function."""
        return len(self.heap)
    
    def __bool__(self):
        """Support boolean evaluation."""
        return len(self.heap) > 0
    
    def __repr__(self):
        """String representation."""
        return f"PriorityQueue({self.heap})"
