# e9, bisq

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.BLUE + titulo + Style.BRIGHT)


# ----------------------------------------------------------

# crear lista vacia donde luego se guardará la cantidad de temperatura
temperaturas= []

# ciclo para conocer de pregunta entre temperatura min y max
for indice in range(1,6):
    # almacenara las temperaturas
    temperatura = []

    #solicitud de temperaturas
    temperatura.append(int(input("Dia %d. Temperatura maxima: " % indice)))
    temperatura.append(int(input("Dia %d. Temperatura minimo: " % indice)))
    temperaturas.append(temperatura)

# mostrar temperatura media
print("Temperaturas medias")
print("======================")

# indice que indica la temperatura media
indice = 1
# ciclo para la temperatura media
for tempertura in temperaturas:
    print("Dia %d, Temperatura media: %f: " %(indice,sum(temperatura)/len(temperatura)))
    indice += 1

# calcular temperatura minima mas pequeña
# tomando en cuenta que es la primera ingresada
temp_min = temperaturas[0][1];
# inicializacion para comparar
for temperatura in temperaturas:
    if temperatura[1] < temp_min:
        temp_min = tempertura[1]

# mostrar los dias con menos temperatura
print("DIas con menos temperaturas")
print("==========================")

# solicitar la temperatura
temp_max = int(input("Ingrese una temperatura: "))
# indice para indicar temperaturas
indice = 1
for temperatura in temperaturas: 
    # coincidir cual es la mayor temperatura
    if temperatura[0] == temp_max:
        print("Dia %d" % indice)
        existe_temperatura = True
    indice +=1
# si no hay coincidencia, enseñar el siguiente mensaje
if not existe_temperatura:
    print("No hay ningun dia con dicha temperatura")