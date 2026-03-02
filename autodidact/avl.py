"""
LEONARDO DANIEL AVIÑA NERI
Fecha: 02/03/2026  (dd/mm/aaaa)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
Email: ld.avinaneri@ugto.mx
UDA: 
DESCRIPTION: 
avl trees

like a bst but it's balanced automatically.
It's balanced if the difference of x = #left_subtree_height - #right_subtree_height = -1, 0, 1

x in [-1,1]

"""

class Node():
    """
    Docstring for Node
    """
    def __init__(self, value=None):
        self.value = value
        self.left = None
        self.right = None
        self.height = 1 # height of the node, keep tree balanced
        

class AVLTRee():
    """
    Docstring for AVLTRee: Adelsón-Velski Yeygueni Landis
    """
    def __init__(self):
        self.root = None

    def height(self, node:Node):
        """  Return the height of a given node  """
        if not node: # if it's None
            return 0
        return node.height
    
    def get_balance_factor(self, node:Node):
        """  Calculates the balance factor: the difference between the left and right subtrees  """
        if not node:
            return 0
        return self.height(node.left) - self.height(node.right)

    # 5:28
    def right_rotate(self, z:Node):
        """  z the (root) node  """
        y:Node = z.left # right node
        T3 = y.right # right child

        # right rotation
        y.right = z # 
        z.left = T3 # t3 becomes the left child of z (root)

        z.height = 1 + max(self.height(z.left), self.height(z.right))

        y.height =  1 + max(self.height(y.left), self.height(y.right))

        return y

    def left_rotate(self, z:Node):
        """  z the (root) node  """
        y:Node = z.right # right node
        T3 = y.left # right child

        # left rotation
        y.left = z # 
        z.right = T3 # t3 becomes the left child of z (root)

        z.height = 1 + max(self.height(z.left), self.height(z.right))

        y.height =  1 + max(self.height(y.left), self.height(y.right))

        return y
    
    def left_right_rotate(self, z:Node):
        """  Docstring for left_right_rotate  """
        z.left = self.left_rotate(z.left)
        return self.right_rotate(z)
    
    def right_left_rotate(self, z:Node):
        """  Docstring for left_right_rotate  """
        z.right = self.right_rotate(z.right)
        return self.left_rotate(z)
    
    def rebalance(self, node:Node):
        """  Docstring for rebalance  """
        balance = self.get_balance_factor(node)

        if balance >1: # right rotation
            if self.get_balance_factor(node.left) < 0:
                return self.left_right_rotate(node)
            return self.right_rotate(node)
        
        if balance < -1: # left rotation
            if self.get_balance_factor(node) > 0:
                return self.right_left_rotate(node)
            return self.left_rotate(node)
        
        return node

    def insert(self, root:Node, value):
        """  Docstring for insert  """
        root.height = 1 + max(self.height(root.left), self.height(root.right))
        return self.rebalance(root)

    def delete(self, root:Node, value):
        """  Docstring for delete  """
        root.height = 1 + max(self.height(root.left), self.height(root.right))
        return self.rebalance(root)

def main():
    """  Docstring for main  """




if __name__ == "__main__":
    main()