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
};

template <typename T>
class LinkedList{

public:
    Node<T>* head; // 1st element
    int size = 0; // n of elements

    // LinkedList(Node<T> head){
    //     this->head = head;
    // }

    LinkedList(T val){
        this->head = new Node<T>(val, NULL);
        this->size = 1;
    }

    LinkedList(){
        head = NULL;
        size = 0;
    }

    void print(){
        
        // Node<T> = head;
        if (head == NULL)
        {
            std::cout << "lista vacia" << "\n";
        }
        else{
            Node<T>* current = head;

            while(current != NULL)
            {
                std::cout << current->value << "\n";
                current = current->next;
            }
            
        }
    }

    // add to the end
    void push(T val){
        Node<T>* newNode = new Node<T>(val, NULL);

        Node<T>* last = getLast();

        if (last != NULL) { // if there's a last, there will be a new last: the newNode
            last->next = newNode;
        } else {
            head = newNode; // there's no nodes, so newNode is the first
        }
        size++;
    }

    // add a Node in index position. return 1 if success otherwise 0
    // int addN(T val, int index){

    //     // ERROR: index out of limits
    //     if (index < 0 || index > size) return 0; 

    //     if (index == 0)  addFirst(T val);
        
    //     else if (index < size){
    //         //
    //     }

    //     else addLast(T val);

    //     return 1; // todo paso bien
    // }


    // void addFirst(T val){
    //     if(head == NULL){ // there's no head, let's create the head

    //         head = new Node<T>(val, NULL);
    //     }
    //     else{ // there's a head, so we should insert the new head
    //         Node<T>* newHead = new Node(val, head);
    //         head = newHead;            
    //     }
    //     size++;
    // }

    // add to the begining
    void addFirst(T val) {
        // elegant version: no if needed because if head is null, the new node always will point to null

        head = new Node<T>{val, head};
        size++;
    }

    Node<T>* getLast(){
        Node<T>* current = head;
        if (current == NULL) return NULL;
        
        while(current->next != NULL)
        {
            current = current->next;
        }
        return current;
    }

};


int main() {
    
    // Node<int> n = Node<int>(99.1f, NULL);
    LinkedList<int> llist = LinkedList<int>();

    // llist.print();

    // std::cout << llist.getLast()->value << "\n";

    llist.addFirst(11);
    llist.addFirst(10);
    // llist.push(11);
    // llist.push(12);
    // llist.push(13);
    // llist.push(14);
    // llist.push(15);

    llist.print();

    std::cout << "last: " << llist.getLast()->value << "\n";
    std::cout << "head: " << llist.head->value << "\n";
    std::cout << "size: " << llist.size << "\n";

    return 0;
}