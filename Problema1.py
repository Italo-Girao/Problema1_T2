import random

def buscar_min_max(arreglo, indice=0, minimo=None, maximo=None):

    if indice == len(arreglo):
        return minimo, maximo

    valor = arreglo[indice]

    if valor % 3 == 0:

        if minimo is None or valor < minimo:
            minimo = valor

        if maximo is None or valor > maximo:
            maximo = valor

    return buscar_min_max(arreglo, indice + 1, minimo, maximo)

n = int(input("Ingrese el tamaño del arreglo: "))

arreglo = [random.randint(10, 9999) for i in range(n)]

print("Arreglo generado:")
print(arreglo)

minimo, maximo = buscar_min_max(arreglo)

if minimo is None:
    print("No existen múltiplos de 3 en el arreglo")
else:
    promedio = (minimo + maximo) / 2

    print("Mínimo múltiplo de 3:", minimo)
    print("Máximo múltiplo de 3:", maximo)
    print("Promedio:", promedio)