print('Calculadora de potencias y reices ')
oper=int(input('Ingrese un operador (potencia = 1  , Raiz cuadrada = 2) :'))
if oper not in [1, 2]:
    print("Error: opción inválida.")
    oper=int(input('Ingrese un operador (potencia = 1  , Raiz cuadrada = 2) :'))
else:
    print("Opción válida. Sigamos...")
num1=float(input('Ingrese el numero :'))
num2=None
if oper == 1:
    print('Elegiste potencia')
    num2=float(input('Porfavor Ingrese el segundo numero'))
def calculadora (num1,num2,oper):
     if oper == 1:
         return num1**num2 
     elif oper == 2:
         while num1 < 0:
             print('Error el numero no debe ser negativo')
             num1=float(input('Ingrese el numero :'))
         return num1**(1/2)
resultado=(calculadora(num1,num2,oper))
print(f'El resultado es {resultado}')