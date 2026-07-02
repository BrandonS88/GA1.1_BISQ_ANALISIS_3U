# e4, bisq

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.BLUE + titulo + Style.BRIGHT)

# ----------------------------------------------------------

# crear lista vacia que se iran agregando valores positivos
lista = []

# solicitar los numeros 
numero = int(input("Ingrese un numero a la lista: "))
# comienza a verificar que sean solo positivos
while numero>=0:
    # agregar elementos
    lista.append(numero)
    numero = int(input("Ingrese un numero a la lista: "))

# mostrar el listado de numeros ingresados
for numero in lista:
    print(numero, " ",end="")