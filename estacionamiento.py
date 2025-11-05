print('\nCONTROL DE ENTRADA DE AUTOS A UN ESTACIONAMIENTO  \n') 

lunes= int(input(" ingrese  cuantos autos ingresaron el Lunes   :  ")) 
while lunes < 0 or lunes > 40 :
    print('Error: El número debe estar entre 0 y 40 de la capacidad del Estacionamiento ')
    lunes = int(input("Ingrese cuántos autos ingresaron el Lunes (0-40): "))
lunes=lunes*15
martes= int(input(" ingrese  cuantos autos ingresaron el Martes   :  ")) 
while martes < 0 or martes > 40 :
    print('Error: El número debe estar entre 0 y 40 de la capacidad del Estacionamiento ')
    martes= int(input("Ingrese cuántos autos ingresaron el Martes (0-40): "))
martes=martes*15
miercoles= int(input(" ingrese  cuantos autos ingresaron el Miercoles  :  ")) 
while miercoles < 0 or miercoles > 40 :
    print('Error: El número debe estar entre 0 y 40 de la capacidad del Estacionamiento ')
    miercoles= int(input("Ingrese cuántos autos ingresaron el Miercoles (0-40): "))
miercoles=miercoles*15
jueves= int(input(" ingrese  cuantos autos ingresaron el Jueves   :  ")) 
while jueves < 0 or jueves > 40 :
    print('Error: El número debe estar entre 0 y 40 de la capacidad del Estacionamiento ')
    jueves = int(input("Ingrese cuántos autos ingresaron el Jueves (0-40): "))
jueves=jueves*15
viernes= int(input(" ingrese  cuantos autos ingresaron el Viernes  :  ")) 
while viernes < 0 or viernes > 40 :
    print('Error: El número debe estar entre 0 y 40 de la capacidad del Estacionamiento ')
    viernes = int(input("Ingrese cuántos autos ingresaron el Viernes (0-40): "))
viernes=viernes*15
sabado= int(input(" ingrese  cuantos autos ingresaron el Sabado  :  ")) 
while sabado < 0 or sabado > 40 :
    print('Error: El número debe estar entre 0 y 40 de la capacidad del Estacionamiento ')
    sabado = int(input("Ingrese cuántos autos ingresaron el Sabado (0-40): "))
sabado=sabado*15
domingo= int(input(" ingrese  cuantos autos ingresaron el Domingo   : ")) 
while domingo < 0 or domingo > 40 :
    print('Error: El número debe estar entre 0 y 40 de la capacidad del Estacionamiento ')
    domingo = int(input("Ingrese cuántos autos ingresaron el Domingo (0-40): "))
domingo=domingo*15
print('\nEl resultado de ganancias el dia Lunes es de : S/',lunes ,'SOLES')
print('El resultado de ganancias el dia Martes es de : S/',martes ,'SOLES')
print('El resultado de ganancias el dia Miercoles es de : S/',miercoles,'SOLES')
print('El resultado de ganancias el dia Jueves es de : S/',jueves,'SOLES' )
print('El resultado de ganancias el dia Viernes es de : S/',viernes,'SOLES' )
print('El resultado de ganancias el dia Sabado es de : S/',sabado,'SOLES')
print('El resultado de ganancias el dia Domingo es de : S/',domingo,'SOLES\n' )
ingresos_semanales=lunes+martes+miercoles+jueves+viernes+sabado+domingo
print('El ingreso de la semana es de S/',str(ingresos_semanales) ,'SOLES' )