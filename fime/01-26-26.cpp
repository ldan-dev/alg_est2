/*
LEONARDO DANIEL AVIÑA NERI
Date: 26/01/2026 (DD/MM/YYYY)
MAJOR: LIDIA
Universidad de Guanajuato - Campus Irapuato-Salamanca
E-mail: ld.avinaneri@ugto.mx
UDA: ALGORITMOS Y ESTRUCTURAS DE DATOS II
DESCRIPTION: 

int *dynArray;
dynArray = (int*) malloc(n * sizeof(int));
if (dynArray == NULL) {
    printf("Memory allocation failed\n");
    exit(1);
}
// Use the array here
// ...
// When done, free the memory
free(dynArray);

*/

#include <iostream>
#include <string>
#include <memory>

using std::string;

class Vector{
public:

    Vector() : _capacity(4), _size(0) {
        _data = std::make_unique<int[]>(_capacity); // ya tengo 4 espacios de memoria por default como placeholder
    }

    // añadir al final
    // tengo espacio? si no, hago un resize con el doble de tamaño
    void push_back(int value){
        if (_size == _capacity) 
        {
            resize(_capacity * this->C);
        }

        _data[_size++] = value;
    }

    // añadir al inicio
    void push_front(int value){
        if (_size == _capacity) 
        {
            resize(_capacity * this->C); // ver si hay espacio, sino, crear más espacio
        }

        // 1. movernos 1 posicion delante (empezar desde atras para no perder elementos)
        // 2. insertar el nuevo elemento al inicio

        // _data[0] = value;

        for (size_t i = _size; i > 0 ; i--)
        {
            _data[i] = _data[i-1];
        }
        _data[0] = value;

        
        _size++;
    }

    int& operator[](size_t i){

        if (i >= _size)
        {
            throw std::runtime_error("Invalid index!");
        }        

        return this->_data[i];
    }

    size_t getSize(){
        return this->_size;
    }

    void print(){
        for (size_t i=0; i < this->_size; i++)
            std::cout << _data[i] << ", ";
        std::cout << "\n";
    }

    ~Vector(){}

private:
    size_t _capacity;
    size_t _size;
    size_t C = 2; // coeficiente de crecimiento

    std::unique_ptr<int[]> _data;

    void resize(size_t newCapacity){
        
        // crear array (puntero) de nuevo tamaño    
        std::unique_ptr<int[]> newData = std::make_unique<int []> (newCapacity);

        for (size_t i = 0; i < _size; i++)
            newData[i] = _data[i]; // copiar del viejo al nuevo

        _data = std::move(newData); // mover el puntero al nuevo array, elimina el data antiguo

        _capacity = newCapacity; // cambiar la capacidad a la nueva
    }

};

int main() {
    
    Vector v1;
    v1.push_back(1);
    v1.push_back(2);
    v1.push_back(3);
    v1.push_back(4);

    v1.print();

    v1.push_front(100);
    v1.print();

    int i = 3;
    std::cout << "v[" << i << "] = " << v1[i] << "\n";

    return 0;
}