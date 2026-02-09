/*
LEONARDO DANIEL AVIÑA NERI
Date: 09/02/2026 (DD/MM/YYYY)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
E-mail: ld.avinaneri@ugto.mx
UDA: ALGORITMOS Y ESTRUCTURAS DE DATOS II
DESCRIPTION: 
*/

#include <iostream>
#include <string>

using std::string;

template <typename T>
class Node{

public:
    T value;
    Node<T>* next;

    Node(){
        this->next = nullptr;
    }

    Node(T val){
        this->value= val;
        this->next = nullptr;
    }

    Node(T val, Node<T>* next){
        this->value= val;
        this->next = next;
    }
};

template <typename T>
class Queue{
public:
    size_t size;
    Node<T>* front;

    Queue(){
        this->size = 0;
        this->front = nullptr;
    }

    Queue(T val){
        this->size = 1;
        this->front = new Node(val);
    }

    // Add to the Tail (end)
    void enqueue(){

    }

    // Remove the head (first).
    void dequeue(){

    }

    // return the front element without removing it
    Node<T>* front(){
        return nullptr;
    }
};

int main() {
    

    return 0;
}