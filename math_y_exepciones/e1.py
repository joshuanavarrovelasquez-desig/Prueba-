import sys

try:
    n1=int(input('Ingrese el numero 1 :'))
    n2=int(input('Ingrese el numero 2 :'))
except ValueError:
    print('Error :Valor no valido.')
    sys.exit(1)
try:
    resultado=n1/n2
except ZeroDivisionError:
    print('errror: no se puede dividir por 0.')
    #salir del programa
    sys.exit(1)
print(f'{n1}/{n2}={resultado}')