# e3, bisq

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.BLUE + titulo + Style.BRIGHT)

# ----------------------------------------------------------

# lista vacia para agregar las notas
notas = []

# recorrer lista para ingresar las notas
for indice in range(1,6):
    while True:
        nota = int(input("Ingrese la nota %d: " % indice))
        if nota>=0 and nota<=100 : break
    notas.append(nota)

# se muestran los resultados
print("Notas: ",end="")
for nota in notas:
    print(nota," ",end="")
# se imprimen las notas media, más alta y la menor
print("Nota media: ", sum(notas)/len(notas))
print("Nota max: ", max(notas))
print("Nota min: ", min(notas))