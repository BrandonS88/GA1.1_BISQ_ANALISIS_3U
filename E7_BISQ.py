# e7, bisq

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.BLUE + titulo + Style.BRIGHT)

# ----------------------------------------------------------

# crear listas vacias donde ingresaran 5 enteros
lista1 = []
lista2 = []
lista3 = []

# recorrer listas para ingresar elementos
for indice in range(1,6):
    lista1.append(int(input("Introduce el elemento %d del vector1: " % indice)))

for indice in range(1,6):
    lista2.append(int(input("Introduce el elemento %d del vector2: " % indice)))

for indice in range(0,):
    lista3.append(lista1[indice] + lista2[indice])

print("La suma de los vectores es: ")
for numero in lista3: 
    print(numero," ",end="")