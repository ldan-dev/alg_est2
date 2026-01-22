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
#include <string>
#include <array>

using std::string;

template <typename T>
void print(T val){
    std::cout << "val: " << val << "\n";
}


template <typename T, size_t N>
class Array{
private:
    size_t _size = N; // size_t = unsigned int (es un alias)
    T _data[N];

    
public:
    Array(){
        std::cout << "constructor" << "\n";
    }

    ~Array(){
        std::cout << "destructor" << "\n";
    }

    size_t size(){
        return this->_size;
    }

    // sobrecarga del operador de corchetes: []
    T& operator[](size_t index){

        if (index >= _size || index < 0)
        {
            throw std::runtime_error("Invalid index!");
        }
        

        return this->_data[index];
    }

};

int main() {
    
    // print("aña");
    // print(12);
    // print(0.5432f);

    std::array<int, 15> a;

    std::cout << "size = " << a.size() << "\n";

    for (size_t i = 0; i < a.size(); i++)
        a[i] = i*i;


    for (size_t i = 0; i < a.size(); i++)
        std::cout << a[i] << " ";

    std::cout << "" << "\n";
    
    // std::cout << "a[i] = " << a[-5] << "\n";

    

    return 0;
}