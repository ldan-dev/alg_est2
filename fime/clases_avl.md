# AVL TREES

## Definition
height: Altura (niveles) de los nodos

## Case and condition of rotations
BF: balance Factor

![alt text](image-1.png)

- ### (LL) Case
For the (main) Node is BF > + 1 and for the left child BF >=0
In this example: 
```
the Node (10) BF = 2 - 0 = 2
the lf. child (5) BF = 1 - 0 = 1
```
So we need to perform a right rotation

![alt text](image-2.png)

Then:
![alt text](image-3.png)


Another example,


![alt text](image-4.png)

![alt text](image-5.png)
------------
## 05-03-26

```cpp

Node* rotateR(Node* node){
    Node* left = node->left; 
    Node* right = node->right; 
    
    left->right = node;
    node->left = right;
}

```