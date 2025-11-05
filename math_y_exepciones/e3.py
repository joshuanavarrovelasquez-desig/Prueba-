try:
    celsius=float(input('Ingrese la temperatura en grado celsius :'))
    fahrenheit=(celsius*9/5) + 32
    print(f'La temperatura en grados fahrenheit es :{fahrenheit}')
except ValueError:
    print('Error : Debe ingresar un numero valido')