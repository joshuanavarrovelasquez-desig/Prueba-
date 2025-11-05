try:
    d=2+'hola '# si comentas esto entra en ZerodivisioError 
except Exception as ex:
    print('Ha habido una excepcion ', type (ex))
#ha habido una excepcion <class 'typeError'>