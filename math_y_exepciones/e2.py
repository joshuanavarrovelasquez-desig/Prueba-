try:
    numerador=float(input('Ingrese el numerador :'))
    denominador=float(input('ingrese el denominador :'))
    resultado=numerador/denominador
    print(f'El resultado de la division es  :{resultado}')
except ValueError:
    print('Error : debe ingresar numeros validos ')
except ZeroDivisionError:
    print('Error : No se puede dividir por 0')