"""
LEONARDO DANIEL AVIÑA NERI
Fecha: 13/04/2026  (dd/mm/aaaa)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
Email: ld.avinaneri@ugto.mx
UDA:
DESCRIPTION:
Queue implementation
"""

from node import Node
from typing import Optional, Any


class Queue:
    """
    **FIFO** First-In First-Out.
    A collection designed for holding elements prior to processing Linear data structure. Like Doctor's waiting room: first patient in is first served
    """

    def __init__(self, value: Any = None):
        """
        Create a queue.
        Head is the first element if specified, otherwise it'll create an empty queue
        """
        self.head = None if value is None else Node(value)
        self.tail: Optional[Node] = self.head  # update it when enqueue
        self.size = 0 if value is None else 1

    # head -> n1 -> n2 -> n3 -> otail -> tail
    def enqueue(self, value: Any):
        """add to the tail"""
        new_node = Node(value)
        if self.size == 0:  # it's empty, create the head
            self.head = self.tail = new_node
        else:
            self.tail.right = new_node  # type: ignore
            new_node.left = self.tail
            self.tail = new_node

        self.size += 1

    def dequeue(self):
        """remove from the head"""
        if self.size == 0:
            raise IndexError("ERROR: queue is empty")

        old_head = self.head
        self.head = self.head.right

        # if head becomes None, queue is empty
        if self.head is None:
            self.tail = None  # reset tail
        else:
            self.head.left = None  # remove reference of old_head

        self.size -= 1
        return old_head

    def front(self, index: Optional[int] = None):
        """Return the front element without removing it or the nth element if specified"""

        if index is None or index == 0:
            return self.head

        if index < 0 or index >= self.size:
            raise IndexError("ERROR: out-of-bounds index")

        i = 0
        node = self.head
        while node.right and i < index:  # type: ignore
            node = node.right  # type: ignore
            i += 1

        return node

    def __str__(self):
        """print"""
        printable = ""
        node = self.front()
        while node:
            printable += f"{node.value} -> "
            node = node.right

        return printable if printable != "" else "the queue is empty"


def main():
    my_queue = Queue(14)
    my_queue.enqueue(15)
    my_queue.enqueue(16)
    my_queue.enqueue(17)
    print(my_queue)
    print(my_queue.dequeue().value)
    print(my_queue)
    print(my_queue.dequeue().value)
    print(my_queue)
    print(my_queue.dequeue().value)
    print(my_queue)
    print(my_queue.dequeue().value)
    print(my_queue)


if __name__ == "__main__":
    main()
