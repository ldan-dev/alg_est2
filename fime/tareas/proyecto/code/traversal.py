"""
LEONARDO DANIEL AVIÑA NERI
Fecha: 21/04/2026  (dd/mm/aaaa)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
Email: ld.avinaneri@ugto.mx
UDA: 
DESCRIPTION: 
"""

def depth_first_print(graph:dict, source): # source: start node
    """
    Explore 1 direction as far as posible before switching directions
    use an stack  (LiFo: Last-In, First-Out)
    """
    stack = [source]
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
def depth_first_print_recursive(graph: dict, current, visited=None):
    """
    dfs recursive
    """
    if visited is None: # initialize visited in first call
        visited = []
        
    if current not in visited:
        visited.append(current)
        
        for neighbor in graph[current]:
            depth_first_print_recursive(graph, neighbor, visited)
            
    return visited

# def depth_first_print_recursive(graph:dict, source): # source: start node
#     """
#     dfs recursive
#     """
#     # print(source)

#     for neighbor in graph[source]: # base case, adjacency list is empty, so it doesn't call the function
#         depth_first_print_recursive(graph, neighbor)





def breath_first_print(params):
    """  
    Explore all directions evenly, first all of the inmediant neighbors of the start node
    Use a queue (FiFo First-In, First-out)
    """
    

def main():
    graph = { 
        'a': ['b','c'],
        'b': ['d'],
        'c': ['e'],
        'd': ['f'],
        'e': [],
        'f': []
    }
    dfs = depth_first_print(graph, 'a') # abdce OR acebdf
    print(dfs)

    dfs_r = depth_first_print_recursive(graph, 'a')
    print(dfs_r)

if __name__ == "__main__":
    main()