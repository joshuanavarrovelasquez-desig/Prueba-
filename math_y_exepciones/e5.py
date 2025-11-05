
def division(a,b):
    try:
        n1=int(input('Ingrese el numero 1 :'))
        n2=int(input('Ingrese el numero 2 :'))
    except ValueError:
        print('Error :Valor no valido.')
    try:
        resultado=a/b
    except ZeroDivisionError:
        print('¡No se puede dividir por cero !')
    else:
        print(resultado)
division(1,0)
