"""
LEONARDO DANIEL AVIÑA NERI
Fecha: 30/04/2026  (dd/mm/aaaa)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
Email: ld.avinaneri@ugto.mx
UDA: 
DESCRIPTION: 

every pair in these edges represents a connection between 2 nodes

edges = [ 
    [i, j], # we can go from 'i' to 'j' and vice-versa
    [k, i],
    [k, j],
    [m, k],
    [k, l],
    [o, n],
]

adjacency list:
graph = {
    i: [j, k],
    j: [i, k],
    k: [i, j, m, l],
    m: [k],
    l: [k],
    o: [n],
    n: [o],
}

min. 50

n = # nodes
e = # edges (arrows)
    
    time: O(e)
    space: O(n)
"""
# from typing import Optional

def build_graph(edges):
    """  build an undirected graph  """
    graph = dict()

    for edge in edges:
        a , b = edge

        if a not in graph: graph[a] = []
        if b not in graph: graph[b] = []
    
        graph[a].append(b)
        graph[b].append(a)
    return graph

def unidrectedPath(edges, nodeA, nodeB):
    """  Docstring for unidrectedPath  """
    graph = build_graph(edges)
    return hasPath_dfs(graph, nodeA, nodeB)


# for acycle graphs
def hasPath_dfs(graph, src, dst):
    if src == dst: return True # base case

    for neighbor in graph[src]:
        if hasPath_dfs(graph, neighbor, dst):
            return True
    
    return False


def hasPath_dfs(graph, src, dst, visited:set = None ):
    """
    depth first search
    (it can be used with cycling graphs, it finds if there's a path between src and dst)
    src: start node (from), dst: destination (to)  
    """

    if visited is None:
        visited = set()

    if src in visited: return False # there's no raison to travel throw this node anymore (avoid infinite recursion)
    if src == dst: return True # base case

    visited.add(src) 

    for neighbor in graph[src]:
        if hasPath_dfs(graph, neighbor, dst, visited):
            return True
    
    return False

# TODO: hastPath dfs with cycles, hasPath with bfs (queue)


def connectedComponentsCount(graph:dict):
    """  it returns how many components are connected (how many 'islands' are connected, (an island it's minimum 2 nodes connected) ) """
    visited = set()
    count = 0

    for node in graph:
        if(explore(graph, node, visited)):
            count +=1

    return count

def explore(graph:dict, current, visited=None):
    """  dfs  """
    if visited is None:
        visited = set()

    if str(current) in visited: return False # the node is visited

    visited.add(str(current))

    for neighboor in graph[current]:
        explore(graph, neighboor, visited)

    return True # already explored all nodes


def largest_component(graph:dict) -> int:
    """  get the largest component ('iland') (the # of max. nodes connected on an 'island')  """
    
    visited = set()
    largest = 0

    for node in graph:
        size = exploreSize(graph, node, visited)
        # largest = size if size > largest else largest
        largest = max(size, largest)

    return largest

def exploreSize(graph:dict, node, visited=None):
    """  return the size of entire nodes in that island/component (dfs) """
    if visited is None:
        visited = set()

    if node in visited: return 0 # avoid to double count a node
    
    visited.add(node)
    size = 1 # current node I'm

    for neighboor in graph[node]:
        size += exploreSize(graph, neighboor, visited)

    return size

def main():
    """  Docstring for main  """
    edges = [
        ['i', 'j'],
        ['k', 'i'],
        ['m', 'k'],
        ['k', 'l'],
        ['o', 'n'],
    ]

    graph = build_graph(edges)
    print(graph)

    print(hasPath_dfs(graph, 'j', 'm'))


    g2 = {
        0: [8, 1, 5],
        1: [0],
        5: [0, 8],
        8: [0, 5],
        2: [3, 4],
        3: [2, 4],
        4: [3, 2],
    }

    print(connectedComponentsCount(g2)) # 2
    print(largest_component(g2)) # 4

if __name__ == "__main__":
    main()