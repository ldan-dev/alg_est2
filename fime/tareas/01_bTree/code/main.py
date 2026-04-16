"""programa principal para probar el b-tree"""

from BTree import BTree  

def separador(titulo: str) -> None:
    """imprime un separador con titulo"""
    print(f"\n{'='*50}")
    print(f"  {titulo}")
    print('='*50)


def main():
    """ejecuta una demo del b-tree"""

    
    # creacion del arbol con grado minimo t=3
    # cada nodo tiene entre 2 y 5 claves (2t-1 = 5)
    separador("Creando B-Tree con grado mínimo t=3")
    arbol = BTree(t=3)
    print("B-Tree creado exitosamente (vacío).")

    
    # insercion de claves
    separador("Inserción de claves")
    claves = [10, 20, 5, 6, 12, 30, 7, 17, 3, 1, 25, 40, 50, 60, 70]
    for clave in claves:
        arbol.insert(clave)
        print(f"  Insertada clave: {clave}")

    print("\nEstructura del árbol por niveles:")
    arbol.display()

    print("\nRecorrido en orden (debe estar ordenado):")
    print(" ->", arbol.inorder())

    
    # busqueda de claves
    separador("Búsqueda de claves")

    busquedas = [12, 25, 99]  # 99 no existe
    for k in busquedas:
        resultado = arbol.search(k)
        if resultado:
            nodo, idx = resultado
            print(f"  Clave {k}: ENCONTRADA en posición {idx} del nodo {nodo.keys}")
        else:
            print(f"  Clave {k}: NO ENCONTRADA")

    
    # actualizacion de claves
    separador("Actualización de claves")

    actualizaciones = [(10, 15), (50, 55), (99, 100)]  # clave vieja, clave nueva
    for vieja, nueva in actualizaciones:
        exito = arbol.update(vieja, nueva)
        if exito:
            print(f"  Actualización {vieja} → {nueva}: EXITOSA")
        else:
            print(f"  Actualización {vieja} → {nueva}: FALLIDA (clave no encontrada)")

    print("\nRecorrido en orden después de actualizaciones:")
    print(" ->", arbol.inorder())

    
    # eliminacion de claves
    separador("Eliminación de claves")

    eliminaciones = [6, 20, 3, 99]  # 99 no existe
    for k in eliminaciones:
        exito = arbol.delete(k)
        if exito:
            print(f"  Eliminación de {k}: EXITOSA")
        else:
            print(f"  Eliminación de {k}: FALLIDA (clave no encontrada)")

    print("\nEstructura final del árbol:")
    arbol.display()

    print("\nRecorrido en orden final:")
    print(" ->", arbol.inorder())

    separador("Fin de la demostración")


if __name__ == "__main__":
    main()