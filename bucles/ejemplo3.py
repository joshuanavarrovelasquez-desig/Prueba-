import math
import os
os.system('cls')
num_ingresar=int(input('Ingresar un numero : '))
def sumatoria(num_ingresar):
    contador=2
    acumulador=0
    while contador<=num_ingresar:
        acumulador=acumulador+contador
        contador+=2
    return  acumulador
result=(sumatoria(num_ingresar))
print(f'El resultado es : {result}')