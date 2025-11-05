import math
import os
os.system('cls')
# radio=float(input('ingrese radio :'))
# h=float(input('ingrese la altura :'))
# def area_cilindro(radio,h):
#     return 2*math.pi*radio*(radio+h)
# print('El área del cilindro es: {:.2f}'.format(area_cilindro(radio,h)))
#ctrl+k ctrl+c
#ctrl+k ctrl+u


#calculadora
op=input('ingrese operador:  ')
n1=int(input('ingrese n1:'))
n2=int(input('ingrese n2:'))
def operacion(op,n1,n2):
    if op =='s' or op=='S':
        resultado=n1+n2
    elif(op=='r' or op=='R'):
        resultado=n1-n2
    elif(op=='m' or op=='M'):
        resultado=n1*n2
    elif(op=='d' or op=='D'):
        if n2==0:
            return 'Eror opcion invalida'
        resultado=n1/n2
    return resultado
print('resultado es :',operacion(op,n1,n2))
