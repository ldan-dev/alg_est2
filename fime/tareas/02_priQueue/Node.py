"""
LEONARDO DANIEL AVIÑA NERI
Fecha: 13/04/2026  (dd/mm/aaaa)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
Email: ld.avinaneri@ugto.mx
UDA:
DESCRIPTION:
"""

from __future__ import annotations

class Node():
    """
    basic structure for storing 1 value at a time
    """
    def __init__(self, value=None, left: Node = None, right: Node = None):
    # def __init__(self, value=None, left: "Node" = None, right: "Node" = None):
        if left is not None and not isinstance(left, Node):
            left = Node(left)
        if right is not None and not isinstance(right, Node):
            right = Node(right)
        self.left = left
        self.right = right
        self.value = value

    def __str__(self):
        return f"{self.value}"


def main():
    n1 = Node("hello bitch")
    print(n1)

if __name__ == "__main__":
    main()