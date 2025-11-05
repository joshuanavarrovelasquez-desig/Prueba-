try:
    #forzamos la excepcion
    x=2/0
except:
    #Se entra ya que ha habido una excepcon 
    print('Entra en excep, ha ocurrido una excepcion ')
finally:
    #tambien entra por que finally es ejecutado siempre
    print('Entra en finally , se ejecuta el bloque finally')
#entra en excep, ha ocurrido una excepcion 
#entra en finally, se ejecuta el bloque finally