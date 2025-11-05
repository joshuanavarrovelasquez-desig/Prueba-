#RULETA RUSA
import random
def Escribir(texto:str): print(texto)
def juego():
    player:int = int(input('Coloque un numero del 1-6:  '))
    bala:int = random.randint(1, 6)
    if((player>6) or (player < 1)):
        Escribir('debe ser un numero dentro del rango de 1 - 6')
        juego()
    elif(bala != player):
        Escribir('El arma no disparo...')
        juego()
    else: Escribir('te has muertado...')
vidas:int=10
def juego2(vidas):
    Escribir('DEBES ADIVINAR EL NUMERO SECRETO\nte diremos si el numero es mayor o menor hasta que lo adivines\npero solo tendras 10 vidas\nEMPEZAMOS!!!')
    tu numero:int=int(input('Coloca un numero'))
    
print(f'*'*10,'Puzzle UNO','*'*10)
juego()