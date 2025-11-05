compra=float(input('ingrese el total de dinero pagado'))
if compra >  200 :
    print('felicidades eres apto para el descuento')
else :
    print('no eres apto')
comprav=compra*0.20
print('tu descuento es de ',comprav)
totalapagar=compra-comprav
print('total a pagar es :', totalapagar)