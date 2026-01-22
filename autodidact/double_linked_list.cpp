/*
LEONARDO DANIEL AVIÑA NERI
Date: 22/01/2026 (DD/MM/YYYY)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
E-mail: ld.avinaneri@ugto.mx
UDA: ALGORITMOS Y ESTRUCTURAS DE DATOS II
DESCRIPTION: 
*/

#include <iostream>
#include <algorithm>
#include <vector>
#include <string>

using std::string;


template <typename T>
class Node{

public:
    T data;
    Node<T>* next;
    Node<T>* prev;

    Node(){}
    
    Node(T data, Node<T>* next, Node<T>* prev){
        this->data = data;
        this->next = next;
        this->prev = prev;
    }

    Node(T data, Node<T>* next){
        this->data = data;
        this->next = next;
        this->prev = nullptr;
    }
};


template <typename T>
class DoubleLinkedList{

public:
    int size = 0;
    Node<T>* head;
    Node<T>* tail;

    DoubleLinkedList(){
        size = 0;
        this->head = nullptr;
        this->tail = nullptr;
    }
    
    DoubleLinkedList(T data){
        this->head = new Node(data, nullptr, nullptr);
    }

    void addFirst(T data){

    }

    void addLast(T data){

    }
    
    void addN(T data){}

    void getN(T data){}
    
    void print(){
        if (size == 0)
        {
            std::cout << "Lista vacía" << "\n";
        }
        
    }

    ~DoubleLinkedList(){}

};


int main(int argc, char const *argv[]) {
    

    return 0;
}