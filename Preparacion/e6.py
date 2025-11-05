nomb_emp=input('Ingrese su nombre:  ')
sueldo_b=float(input('Ingrese su sueldo basico: '))
def total_a_pagar(sueldo_b):
    return (sueldo_b*0.10)+sueldo_b
print('\n-PROGRAMA DE PAGO-\n\n' f'HOLA {nomb_emp}\n'  '{:>10} : {:^7.2f}'.format('SUELDO TOTAL',total_a_pagar(sueldo_b)))