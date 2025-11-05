#escribir un programa para calcular cuanto se debe pagfar al proveedor.
#es impuesto es de 18%
nom_pro=input('Ingrese nombre del proveedor: ')
deuda_t=float(input('Ingrese deuda a pagar: '))
def pago(deuda_t):
    return (deuda_t*0.18)+deuda_t
print('{:>10} | {:^7}'.format('Importe',deuda_t))
print('{:>10} | {:^7}'.format('IGV','18%'))
print('{:>10} | {:^7}'.format('TOTAL',pago(deuda_t)))