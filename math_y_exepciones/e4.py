suma=0
while True:
    entrada=input('Ingrese un numero (o "fin" para terminar) :')
    if entrada.lower() =='fin':
        break
    try:
        numero=float(entrada)
        suma+=numero
    except ValueError:
        print('Error debe ingresar un numero valido.')
        
print(f'La suma de los numeros ingresados es {suma}')