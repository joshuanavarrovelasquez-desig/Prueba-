num1=int(input('INGRESE EL PRIMER NUMERO: '))
num2=int(input('INGRESE EL SEGUNDO NUMERO: '))
def suma(num1,num2):
    if num1<num2:
        print('El primer numero ingresado es el mayor')
    elif num1>num2:
        print('El segundo numero ingresado es el mayor')
    else:
        print('Ambos numeros son iguales')
    return num1+num2
resul=(suma(num1,num2))
print(f'La suma de ambos numeros es :{resul}')
