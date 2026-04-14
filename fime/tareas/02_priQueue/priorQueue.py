"""
LEONARDO DANIEL AVIÑA NERI
Fecha: 13/04/2026  (dd/mm/aaaa)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
Email: ld.avinaneri@ugto.mx
UDA:
DESCRIPTION:
priority queue implementation in python
"""

from typing import Optional, Any


class Node:
    def __init__(self, data: Any, priority):
        self.data = data
        self.priority = priority
        self.next = None
        self.previous = None


# Priority Queue - Higher priority (lower num) items are dequeued first
class PriorityQueue:
    def __init__(self):
        self.head: Optional[Node] = None
        self.tail: Optional[Node] = None
        self.size: int = 0

    # Add to the Tail
    def enqueue(self, data, priority):
        new_node = Node(data, priority)

        # If queue is empty
        if self.is_empty():
            self.head = new_node
            self.tail = new_node
            self.size += 1
            return

        # If new node has higher priority than head
        if priority < self.head.priority:  # type: ignore
            new_node.next = self.head
            self.head.previous = new_node
            self.head = new_node
            self.size += 1
            return

        # find the position to insert based on priority
        current = self.head
        while current.next and current.next.priority <= priority:
            current = current.next

        # insert new node
        if current == self.tail:
            self.tail.next = new_node
            new_node.previous = self.tail
            self.tail = new_node
        else:
            new_node.next = current.next
            new_node.previous = current
            current.next.previous = new_node
            current.next = new_node

        self.size += 1

    # remove the head
    def dequeue(self):
        if self.is_empty():
            raise IndexError("Priority Queue is empty")

        data = self.head.data
        priority = self.head.priority

        self.head = self.head.next

        if self.head is None:
            self.tail = None
        else:
            self.head.previous = None

        self.size -= 1
        return priority, data

    # Return the front element without removing it
    def front(self):
        if self.is_empty():
            raise IndexError("Priority Queue is empty")
        return self.head.priority, self.head.data

    def is_empty(self):
        return self.head is None

    def size(self):
        return self.size

    def __str__(self):
        if self.is_empty():
            return "Priority Queue: []"

        items = []
        current = self.head
        while current is not None:
            items.append(f"({current.priority}, {current.data})")
            current = current.next

        return "Priority Queue: [" + ", ".join(items) + "]"


def main():
    p_queue = PriorityQueue()
    p_queue.enqueue("To eat", -1)
    p_queue.enqueue("Walk", 2)
    p_queue.enqueue("Play Xbox", 3)
    p_queue.enqueue("Sleep", 1)

    print(p_queue)
    print("Must important task: ", p_queue.dequeue())
    print(p_queue)


if __name__ == "__main__":
    main()
