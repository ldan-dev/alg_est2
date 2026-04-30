"""
LEONARDO DANIEL AVIÑA NERI
Fecha: 21/04/2026  (dd/mm/aaaa)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
Email: ld.avinaneri@ugto.mx
UDA: 
DESCRIPTION: 
"""

def depth_first_traversal(graph:dict, node): # node: start node
    """
    Explore 1 direction as far as posible before switching directions
    use an stack  (LiFo: Last-In, First-Out)
    """
    stack = [node]
    visited = []

    while len(stack) > 0:
        current = stack.pop() # remove the top of my stack
        
        if current is not None and current not in visited: # if node is not visited (avoid repetitions) and adjacency list is not empty
            # print(current)
            visited.append(current)
            for neighbor in graph[current]:
            # for neighbor in reversed(graph[current]): # same output
                stack.append(neighbor)
    return visited

# recursively
def depth_first_traversal_recursive(graph: dict, current, visited=None):
    """
    dfs recursive
    """
    if visited is None: # initialize visited in first call
        visited = []
        
    if current not in visited:
        visited.append(current)
        
        for neighbor in graph[current]:
            depth_first_traversal_recursive(graph, neighbor, visited)
            
    return visited

def depth_first_print_recursive(graph:dict, node): # node: start node
    """
    dfs recursive
    """
    # print(node)

    for neighbor in graph[node]: # base case, adjacency list is empty, so it doesn't call the function
        depth_first_print_recursive(graph, neighbor)


def depth_first_print(graph:dict, node): # node: start node
    """
    Explore 1 direction as far as posible before switching directions
    use an stack  (LiFo: Last-In, First-Out)
    """
    stack = [node]

    while len(stack) > 0:
        current = stack.pop() # remove the top of my stack (last-in)
        
        for neighbor in graph[current]:
        # for neighbor in reversed(graph[current]): # same output
            stack.append(neighbor)


def breath_first_print(graph, node):
    """  
    Explore all directions evenly, first all of the inmediant neighbors of the start node
    Use a queue (FiFo First-In, First-out)
    """
    queue = [node]

    while len(queue) > 0:
        current = queue.pop(0) # remove first element
        print(current)
        for neighbor in graph[current]:
            queue.append(neighbor) # add to the back

def breath_first_traversal(graph, node):
    """  
    Explore all directions evenly, first all of the inmediant neighbors of the start node
    Use a queue (FiFo First-In, First-out)
    """
    queue = [node]
    visited = []

    while len(queue) > 0:
        current = queue.pop(0) # remove first element

        if current is not None and current not in visited:
            visited.append(current)

        for neighbor in graph[current]:
            queue.append(neighbor) # add to the back
    return visited

def main():
    graph = { 
        'a': ['c','b'],
        # 'a': ['b','c'],
        'b': ['d'],
        'c': ['e'],
        'd': ['f'],
        'e': [],
        'f': []
    }
    dfs = depth_first_traversal(graph, 'a') # abdce OR acebdf
    print(dfs)

    dfs_r = depth_first_traversal_recursive(graph, 'a')
    print(dfs_r)

    # breath_first_print(graph, 'a')

    bfs = breath_first_traversal(graph, 'a') # acbedf
    print(bfs)

if __name__ == "__main__":
    main()