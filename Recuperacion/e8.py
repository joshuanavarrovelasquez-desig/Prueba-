#Ejercicio 1
# varia=0
# for i in range(1,11):
#     varia+=i
#     print(varia)
#Ejercicio2
# notas=[12,14,9,20,11]
# suma=0
# for x in (notas):
#     suma+=x
# re=suma/len(notas)
# print(re)
#Ejercicio3
# colores=('Amarillo','Azul','Verde')
# for i in range(len(colores)):
#     if i==1:
#         print(f'El color del medio es:',colores[i])
#Ejercicio4
# dicii={'nombre':'Joshua',
#        'edad':14,
#        'ciudad':'Lima'}
# print('hola soy{} tengo {} y vivo en{}'.format(dicii['nombre'],dicii['edad'],dicii['ciudad']))
#Ejercicio5
# import math
# r_c=float(input('Ingrese Radio del circulo : '))
# area=math.pi*math.pow(r_c,2)
# print('El area es : {:.2f}'.format(area))
#Ejercicio6
# try:
#     num=float(input('Ingrese un numero plis '))
#     div=10/num
#     print(div)
# except Exception as e:
#     print("Ocurrió un error:", e)
# except ValueError:
#     print('Ingrese un numero! no texto sonso')
# except ZeroDivisionError:
#     print('No se puede dividir por 0 imbecil')
# Ejercicio7
# n=0
# while n<5:
#     n+=1
#     print(n)
# Ejercicio8
# for i in range(1,10+1):
#     if i%2==0:
#         print(i,'Es numero par')
#     else:
#         print(i,'Es numero impar')
# Ejercicio9
# listitia=[]
# n1=input('Dame un nombre')
# n2=input('Dame un nombre')
# n3=input('Dame un nombre')
# listitia.append(n1)
# listitia.append(n2)
# listitia.append(n3)
# print(listitia)
#Ejercicio10
import math
listitia=[{'nombre':'Juana','Notas':18},{'nombre':'Pedro','Notas':15},{'nombre':'Ana','Notas':10}]
for alumnos in (listitia):
    raiz=math.sqrt(alumnos['Notas'])
    print(f'Alumno:{alumnos["nombre"]} | Raiz de su nota {raiz:.2f}')