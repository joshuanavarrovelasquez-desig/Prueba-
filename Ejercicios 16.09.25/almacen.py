print('\n     BOLETA DE COMPRA')
nclient= input('Ingrese nombre del cliente: ')
dni = int(input('Ingrese DNI del cliente: '))
art1 = input('Ingrese primer articulo comprado : ')
p1 = float(input('Precio de ' +art1+': S/:'))
cant1 = int(input('Cantidad: '))
art2 = input('Ingrese segundo  articulo comprado : ')
precio2 = float(input('Precio de ' + art2 + ': S/:' ))
cant2 = int(input('Cantidad: '))
subtotal1 = p1 * cant1
subtotal2 = precio2 * cant2
subtotal = subtotal1 + subtotal2
igv = subtotal * 0.18   
total = subtotal + igv
print('----------------------------------')
print('\n     BOLETA DE COMPRA ')
print('Cliente:', nclient ,'      |')
print('DNI:', dni ,'         |')
print('----------------------------------')
print('\nDetalle de tus articulos:          |')
print(f'{art1} x {cant1} -> S/: {subtotal1:.2f}                 |')
print(f'{art2} x {cant2} -> S/: {subtotal2:.2f}              |')
print('----------------------------------')
print(f'Subtotal:S/: {subtotal:.2f}                |')
print(f'IGV (18%): S/: {igv:.2f}               |')
print(f'TOTAL: S/: {total:.2f}                  |')
print('----------------------------------')
print('¡Gracias por tu compra!')
    