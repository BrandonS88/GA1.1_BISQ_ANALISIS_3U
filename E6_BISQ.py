# e6, bisq

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.BLUE + titulo + Style.BRIGHT)

# ----------------------------------------------------------

# crear lista con los dias ultimos de cada mes
dias = [31,28,31,30,31,30,31,31,30,31,30,31]
# crear lista con los meses del anio
nombre_mes = ['Enero','Febrero','Marzo','Abril','Mayo','Junio','Julio','Agosto','Septiembre','Octubre','Noviembre','Diciembre']

# verficacion del mes de acuerdo al numero y nombre
while True:
    mes = int(input("Introduce un mes (1-12): "))
    if mes < 1 or mes >12:
        print("Error mes incorrecto.")
    if mes>=1 and mes<= 12: break

print("El mes de ", nombre_mes[mes-1],"tiene ",dias[mes-1],"dias!")