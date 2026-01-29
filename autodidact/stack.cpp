/*
LEONARDO DANIEL AVIÑA NERI
Date: 26/01/2026 (DD/MM/YYYY)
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
    // Node<T>* prev;

    Node(){}

    Node(T val){
        this->value = val;
        this->next = nullptr;
        // this->prev = nullptr;
    }
    
    Node(T val, Node<T>* next){
        this->value = val;
        this->next = next;
        // this->prev = nullptr;
    }

    // Node(T val, Node<T>* next, Node<T>* prev){
    //     this->value = val;
    //     this->next = next;
    //     // this->prev = prev;
    // }
    
};

template <typename T>

// LIFO: Last In- First Out
class Stack{ 

public:
    size_t size;
    Node<T>* top; 

    Stack(){
        this->top = nullptr;
        this->size = 0;
    }
    
    Stack(T val){ 
        this->top = new Node(val);
        this->size = 1;
     }

    // add to the top
    // void push(T val){

    //     // transaction between top and newTop
    //     Node<T>* oldTop = this->top; // old top
    //     this->top = new Node(val, oldTop); //Node(val, next)
    //     // oldTop->next = this->top;
    //     size++;
    // }

    // add to the top
    void push(T val){
        Node<T>* newTop = new Node<T>(val, this->top); // newTop->next = top
        this->top = newTop;
        size++;
    }

    // remove from the top
    Node<T>* pop(){}

    //  Return the top item without removing.
    // args
    // if index = 0 OR unespecified return the top (head)
    // otherwise return an element in the specified index
    Node<T>* peek(size_t index = 0){
        if (index == 0)  return top;
        
        if ( index >= size) // index < 0 --> size t es unsigned int, asi que ya no se valida
        {
            throw std::runtime_error("Invalid index!");
        }
        // move to index position and return element
        
        Node<T>* current = this->top;
        size_t i = 0;
        while (current!= nullptr && i < index)
        {
            current = current->next;
            i++;
        }
        
        return current;
    }


    void print(){

        Node<T>* current = top;
        while(current != nullptr)
        {
            std::cout << current->value << ", ";
            current = current->next;
        }
        std::cout << "\n";
    }

    ~Stack(){
        
    }


};

int main() {

    Stack myStack = Stack<int>();
    
    myStack.push(1);
    myStack.push(2);
    myStack.push(3);
    myStack.push(4);
    myStack.push(5);

    myStack.print();

    int i = 2;
    std::cout << "peek(" << i << ") = " << myStack.peek(i)->value << "\n";

    return 0;
}