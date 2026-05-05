"""
LEONARDO DANIEL AVIÑA NERI
Fecha: 05/05/2026  (dd/mm/aaaa)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
Email: ld.avinaneri@ugto.mx
UDA: 
DESCRIPTION:

"""
from collections import deque

def shortest_path(edges, nodeA, nodeB):
    """  bfs approach (path = # edges)  """
    graph = build_graph(edges)

    visited = {nodeA}
    # queue = [[nodeA, 0]] # [ [node, distance] ]
    queue = deque([ [nodeA, 0] ]) # [ [node, distance] ]

    while len(queue) > 0:
        # node, distance = queue.pop(0) # remove 1st element
        node, distance = queue.popleft() # remove 1st element

        if node == nodeB: return distance # we found the node!

        # otherwise, we keep searching
        for neighboor in graph[node]:
            if neighboor not in visited:
                queue.append([neighboor, distance + 1]) # distance + 1 for growing counting the distance
                visited.add(neighboor)

    return -1 # node not foud, there's no path that connects nodeA and nodeB

def build_graph(edges:list):
    """  Docstring for edges_to_list  """
    graph = dict()

    for edge in edges:
        a , b = edge

        if(a not in graph): graph[a] = []
        if(b not in graph): graph[b] = []

        graph[a].append(b)
        graph[b].append(a)

    return graph

def main():
    edges = [
        ['w','x'],
        ['x','y'],
        ['z','y'],
        ['z','v'],
        ['w','v']
    ]

    print(shortest_path(edges, 'w', 'z')) # 2



if __name__ == "__main__":
    main()