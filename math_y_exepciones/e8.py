try:
    #se fuerza excepcion 
    x=2/0
except:
    print('Entra en excep, ha ocurrido una excepcion ')
else:
    print('Entra en else, no ah ocurrido una excepcion')
finally:
    print('Entra en finally , se ejecuta el bloque finally')