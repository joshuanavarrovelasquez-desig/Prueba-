print('\nCERAMICOS DE UNA EMPRESA ')
x=float(input('Ingrese la altura de la habitacion en Metros:'))
y=float(input('Ingrese el ancho de la habitacion en Metros:'))
n_caja_ceramicos=11
area_ceramico=0.40*0.40 #m2
area_habitacion = x*y #m2
numero_ceramicos=area_habitacion/area_ceramico
area_caja=n_caja_ceramicos * area_ceramico
cajas_necesarias=area_habitacion/area_caja
print("La cantidad necesarias de cajas de ceramicas es de:", str(round(cajas_necesarias,0)),'cajas')