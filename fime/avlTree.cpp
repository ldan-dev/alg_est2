/*
LEONARDO DANIEL AVIÑA NERI
Date: 12/03/2026 (DD/MM/YYYY)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
E-mail: ld.avinaneri@ugto.mx
UDA: Object Oriented Programming 1
DESCRIPTION: 
*/

#include <iostream>
#include <algorithm>
#include <vector>
#include <string>

using std::string;



class Node{
public:
    int value;
    Node* left = nullptr;
    Node* right = nullptr;

    Node(int value){
        this->value = value;
        this->left = nullptr;
        this->right = nullptr;
    }
};

class BinaryTree{
public:
    Node* root;

    virtual Node* insert(Node* node, int value){
        if (this->root == nullptr)
        {
            this->root = new Node(value);
        }else{
            _insert_recursive(root, value);
        }
        
    }

    void _insert_recursive(Node* current, int value){
        if(value < current->value){
            if (current->left == nullptr)
                current->left = new Node(value);
            else
                _insert_recursive(current->left, value);
        }
        else if(value > current->value){
            if (current->right == nullptr)
                current->right = new Node(value);
            else
                _insert_recursive(current->right, value);
        }
        // else : element already exist
    }

    void inorder(Node* node){ // node=root // empezamos por el root

        if(node!=nullptr){
            inorder(node->left);
            std::cout << node->value << "\n";
            inorder(node->right);
        }
    }

    // busquedas en profundidad
    // // al recorrerlo en orden el bst nos da sus elementos en orden (menor a mayor)
    // void inorder(Node* node){ // node=root // empezamos por el root

    //     if(node!=null){
    //         inorder(node->left)
    //         print(node->value)
    //         inorder(node->right)
    //     }
    // }

    // // serializar (copiar) o guardar un arbol, como guardarlo en un txt, 
    // void preorder(Node* node){ // node=root // empezamos por el root

    //     if(node!=null){
    //         print(node->value) // 7, 5
    //         preorder(node->left) // 
    //         preorder(node->right) // 
    //     }
    // }

    // // para borrar el arbol (liberar memoria)
    // void postorder(Node* node){ // node=root // empezamos por el root
    //     if(node!=null){
    //         postorder(node->left) // 5 -> 1 -> | 
    //         postorder(node->right) // 1 -> 3
    //         print(node->value) // 3, 
    //     }
    // }

    // busquedas en anchura


};

class AVLTree : public BinaryTree{
    int height(Node* node){
        if(node == nullptr) return 0;

        return std::max(height(node->left), height(node->right)) + 1;
    }

    int balanceFactor(Node* node){
        return height(node->left) - height(node->right);
    }

    Node* insert(Node* node, int value) override {
        

        int balance = balanceFactor(node);
        if (balance > 1 && value < node->left->value)
        {
            return rotateRight(node);
        }
        if (balance < -1 && value < node->right->value)
        {
            return rotateLeft(node);
        }

        // dobles
        if (balance > 1 && value > node->left->value)
        {
            node->left = rotateLeft(node);
            return rotateRight(node);
        }
        if (balance > 1 && value < node->right->value)
        {
            node->right = rotateRight(node);
            return rotateLeft(node);
        }
        
    }

    Node* rotateRight(Node* node){
        Node* left = node->left;
        Node* right = node->right;

        left->right = node;
        node->left = right;
        return left;
    }

    Node* rotateLeft(Node* node){
        Node* right = node->right;
        Node* left = node->left;

        right->left = node;
        node->right = left;
        return right;
    }
};


int main(int argc, char const *argv[]) {

    

    return 0;
}
