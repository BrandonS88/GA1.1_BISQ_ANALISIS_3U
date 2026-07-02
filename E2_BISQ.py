# e2, bisq

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.BLUE + titulo + Style.BRIGHT)

# ----------------------------------------------------------

# Crear listas vacias para llenarlas con 5 cadenas de caracteres
lista1 = []
lista2 = []

# recorrido de lista1 y leer cada elemento por teclado
for indice in range(1,6):
    lista1.append(input("Ingrese la cadena %d:" % indice))

# se copia la lista 1 en la lista2 en orden inverso
lista2 = lista1[::-1]

# recorrido de lista2 para mostrarlo
for cadena in lista2:
    print(cadena)