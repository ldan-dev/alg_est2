/*
LEONARDO DANIEL AVIÑA NERI
Date: 19/01/2026 (DD/MM/YYYY)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
E-mail: ld.avinaneri@ugto.mx
UDA: Object Oriented Programming 1
DESCRIPTION: 
*/

#include <iostream>
#include <string>

using std::string;


template <typename T>
class Node
{
public:
    T value;
    Node<T>* next;

    Node(T value, Node<T>* next) { 
        this->value = value;
        this->next = next;
    }

    Node(){}
};


template <typename T>
class LinkedList{

public:
    Node<T>* head; // 1st element
    Node<T>* tail; // last element
    int size = 0; // n of elements

    LinkedList(T val){
        this->head = new Node<T>(val, NULL);
        this->tail = head;
        this->size = 1;
    }

    LinkedList(){
        head = NULL;
        tail = NULL;
        size = 0;
    }

    //destructor: free memory
    ~LinkedList(){

        Node<T>* current = head;

        while (current != NULL)
        {
            Node<T>* next = current->next;
            delete current;
            current = next;
        }
        head = NULL;
        tail = NULL;
        size = 0;
    }

    void print(){
        if (head == NULL)
            std::cout << "lista vacia" << "\n";
        else{
            Node<T>* current = head;

            std::cout << "[";
            while(current != NULL)
            {
                std::cout << current->value << ", ";
                current = current->next;
            }            
            std::cout << "]\n";
        }
    }


    // add a Node in index position. return 1 if success otherwise 0
    int addN(T val, int index){

        // ERROR: index out of limits
        if (index < 0 || index > size) return 0; 

        if (index == 0)  addFirst(val);
        
        else if (index < size){
            // move index positions

            Node<T>* previous = getN(index - 1);
            
            Node<T>* newNode = new Node(val, previous->next); // newNode->next =
            previous->next = newNode;

            size++;
            // Node<T> newNode = Node(); // newNode->next =
            // newNode.value = val;
            // newNode.next = previous->next;
            // previous->next = newNode;
        }
        else { addLast(val); } // index>=size

        return 1; // todo paso bien
    }

    
    // add to the begining
    void addFirst(T val){
        if(head == NULL){ // there's no head, let's create the head
            head = new Node<T>(val, NULL);
            tail = head; // there's no elements, so the head is the tail (1 element)
        }
        else{ // there's a head, so we should insert the new head
            Node<T>* newHead = new Node(val, head); // newHead->next = oldHead;
            head = newHead;            
        }
        size++;
    }

    // add to the end
    void addLast(T val) {
        Node<T>* newNode = new Node<T>(val, NULL);

        if (head == NULL) { // there's no head, create the head
            head = newNode;
            tail = newNode; // cuz there's only 1 node (the head) the tail is the head (newNode)
        } else {
            tail->next = newNode; // add the new node
            tail = newNode; // update tail
        }
        size++;
    }

    void push(T val){
        addLast(val);
    }

    // get the node with 'index'
    Node<T>* getN(int index){

        if(index < 0 || index >= size) return NULL; // index out of limits

        Node<T>* current = head;
        if (current == NULL) return NULL; // there're no nodes
        
        if (index == size - 1) return tail; // last element

        int n = 0;
        while(current != NULL && n < index)
        {
            current = current->next;
            n++;
        }
        return current; // if index=0, returns the head
    }


    Node<T>* getLast(){
        return this->tail;
    }

    // Node<T>* getLast(){
    //     Node<T>* current = head;
    //     if (current == NULL) return NULL;
        
    //     while(current->next != NULL)
    //     {
    //         current = current->next;
    //     }
    //     return current;
    // }

};


int main() {
    
    // Node<int> n = Node<int>(99.1f, NULL);
    LinkedList<int> llist = LinkedList<int>();

    // llist.print();

    // std::cout << llist.getLast()->value << "\n";

    llist.addFirst(11);
    llist.addFirst(10);
    llist.addLast(13);
    llist.addLast(14);
    llist.addLast(15);
    // llist.push(12);
    // llist.push(13);
    // llist.push(14);
    // llist.push(15);

    std::cout << "last: " << llist.getLast()->value << "\n";
    std::cout << "head: " << llist.head->value << "\n";
    std::cout << "size: " << llist.size << "\n";
    
    std::cout << "print:" << "\n";
    llist.print();
    
    int n = 3;
    std::cout << "get(" << n << ") = " << llist.getN(n)->value << "\n";

    std::cout << "add(100," << n << "):" << "\n";
    llist.addN(100, n);

    llist.print();

    return 0;
}