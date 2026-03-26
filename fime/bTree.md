

An address of a disck is a block address , it's mencioned in the form (track number, sector number)

Block 512 bytes

![alt text](image-6.png)

to reach a particular byte on a disk, we should know track number, sector number and the offset (the number of bytes from the beginning of the block)
![alt text](image-7.png)

![alt text](image-8.png)

![alt text](image-9.png)

![alt text](image-10.png)

![alt text](image-11.png)

In total, we need 4+1 = 5 blocks for accesig in the db record: 4 for the index and 1 for the data block (the block that contains the record). In the other hand, without an index, we need to read all (in this case 25)

If we have an index for the index, we need to read 2 block for the index of the index and 1 block for the index and 1 block for the data block, in total 3 blocks.
![alt text](image-12.png)


We want self-manage high level index, so we can have a tree of indexing so the final thing is we want self-manage multi-level index, which is called B-tree. B-tree is a self-balancing tree data structure that maintains sorted data and allows for efficient insertion, deletion, and search operations. It is commonly used in databases and file systems to store and manage large amounts of data.


# m-way search tree
![alt text](image-13.png)


4-way, so 3 keys and 4 child pointers, the number of keys is one less than the number of child pointers. The keys are sorted in increasing order, and the child pointers are arranged such that all keys in the left subtree are less than the first key, all keys in the middle subtree are between the first and second key, and all keys in the right subtree are greater than the second key.

![alt text](image-14.png)

- cp: child pointer
- rp: record pointer

B-Trees are M-way search trees that:
<!-- - Are balanced, meaning that all leaf nodes are at the same level.
- Have a variable number of keys and child pointers, with a minimum and maximum number of keys per node.
- Allow for efficient insertion, deletion, and search operations.
 -->

if the degree is M
1. ceil(M/2) children bust be in every node
        Ex: M=10, every node must have 5 children

2. root can have minimum two children (can have one key)

3. All leafs at same level

4. creation process: bottom up,

When the node was a fill there was a no free space then for inserting a key, we have splitted a node and one of the key we have send it on
<!-- 2. You can create a next node only if the current node is at least half of filled with a children -->

![alt text](image-15.png)

![alt text](image-16.png)

The tree is growing upwards

![alt text](image-17.png)

![alt text](image-18.png)

![alt text](image-19.png)

![alt text](image-20.png)
10, 20, 30,    35

![alt text](image-21.png)

3 levels:
![alt text](image-22.png)

# reglas

libro de cort
1. grado minimo t<2
2. k por nodo t-1
3. k-max: 2t-1
4. h = t
5. h max = 2t

# ejemplo con t=3

0. la raiz en claves puede tener entre 1 y 5 claves (t-1 y 2t-1)
1. grado minimo t>=2
2. k min por nodo t-1 = 2
3. k-max: 2t-1 = 5
4. h = t = 3
5. h max = 2t = 6