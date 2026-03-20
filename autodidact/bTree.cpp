/*
LEONARDO DANIEL AVIÑA NERI
Date: 20/03/2026 (DD/MM/YYYY)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
E-mail: ld.avinaneri@ugto.mx
UDA: ALGORITMOS Y ESTRUCTURAS DE DATOS II
DESCRIPTION: 
B Tree
*/
#include <iostream>
#include <string>
#include "bTree.h"

int main() {

    BTree<int> intTree(2);
    intTree.insertIterative(10);
    intTree.insertIterative(20);
    intTree.insertRecursive(5);
    intTree.insertRecursive(6);
    intTree.insertRecursive(12);
    intTree.insertIterative(30);
    intTree.insertIterative(7);
    intTree.insertIterative(17);

    intTree.print();

    if (intTree.containsIterative(12)) {
        std::cout << "12 exists" << '\n';
    }

    intTree.updateValueRecursive(12, 13);
    intTree.removeRecursive(20);
    intTree.print();

    BTree<std::string> stringTree(2);
    stringTree.insertRecursive("mango");
    stringTree.insertIterative("apple");
    stringTree.insertIterative("orange");
    stringTree.print();

    return 0;
}