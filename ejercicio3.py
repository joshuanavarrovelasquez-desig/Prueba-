# realiza una aplicacion utilizando funciones definidas
# por el usuario para hallar lo solicitado utilizar 
# la funcion math,considere la formula para calcular la
# altura de una bola en movimiento vertical , 
# con una velocidad inicial hacia ariiba V0
import math
import os

def calcular_altura(v0, t):
    g = 9.81
    h = v0 * t - 0.5 * g * math.pow(t, 2)
    return h
def x():
    print('=' * 10 + ' ALTURA DE UNA BOLA EN MOVIMIENTO VERTICAL ' + '=' * 10)
    v0 = float(input('Ingrese la velocidad inicial (m/s): '))
    t = float(input('Ingrese el tiempo transcurrido (s): '))
    altura = calcular_altura(v0, t) 
    print(f'\nA los {t} segundos, la altura de la bola es: {altura:.2f} metros')
x()
