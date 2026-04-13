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

from Node import Node
from typing import Optional


class Queue:
    """
    **FIFO** First-In First-Out.
    A collection designed for holding elements prior to processing Linear data structure. Like Doctor's waiting room: first patient in is first served
    """

    def __init__(self, head: Optional[Node] = None):
        """
        Create a queue.
        Head is the first element if specified, otherwise it'll create an empty queue
        """
        self.head = head
        self.tail = None  # update it when enqueue
        self.size = 0

    def enqueue(value):
        """add to the tail"""
        pass

    def dequeue(value):
        """remove from the tail"""
        pass

    def front(index=None):
        """Return the front element without removing it or the nth element if specified"""
        pass


def main():
    """Docstring for main"""


if __name__ == "__main__":
    main()
