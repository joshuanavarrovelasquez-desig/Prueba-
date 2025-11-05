#imprimir todos los numeros impares menores que 100
import math
import os
os.system('cls')
num=0
while num<=100:
    if num%2==1:
        print (num)
    num+=1
   
numero=int(input('Ingrese cualquier numero'))
if numero % 2 == 0:
    print("Es par")
else:
    print("Es impar")

