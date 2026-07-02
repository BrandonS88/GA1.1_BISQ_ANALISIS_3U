# e1, bisq

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.BLUE + titulo + Style.BRIGHT)

# ----------------------------------------------------------

# crear listas vacias para su utilidad 
nombres = []
edades = []

# inicializar las listas hasta que se introduzca "*"
while True: 
    nombre = input("Indique el nombre de un alumno: ")
    if nombre != "*":
        # conteo de cuantos alumnos se han ingresado
        nombres.append(nombre)
        # ingreso de conteo de las edades
        edades.append(int(input("Indique su edad: ")))
    if nombre == "*": break;

# calcular la edad maxima 
edad_max = max(edades)
# alumnos mayores de edad
print("Alumnos mayores de edad")
print("========================")
for nombre,edad in zip(nombres,edades):
    if edad >= 18:
        print(nombre)

# mostrar los alumnos mayores de edad
print("Alumnos mayores")
print("===============")
for nombre, edad in zip(nombres,edades):
    if edad == edad_max:
        print(nombre)