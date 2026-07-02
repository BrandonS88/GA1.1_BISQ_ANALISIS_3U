# e5, bisq

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.BLUE + titulo + Style.BRIGHT)

# ----------------------------------------------------------

import random
# creacion de una lista vacia
lista = []

# verifica una lista con valores aleatorios
for indice in range (1,11):
    lista.append(random.randint(1,10))

# ordenar la lista
lista.sort()

# recorrer el vector ordenado
for numero in lista:
    print(numero,end="")