print(f'El problema es         5x³Y²\n'
      '                      ---------\n'
      '                        ⁴√2c³\n')
x:float=float(input('Asignale un valor a X: '))
y:float=float(input('Asignale un valor a Y: '))
c:float=float(input('Asignale un valor a C: '))
print(f'El reultado de         5x³Y²\n'
      '                      ---------\n'
      '                        ⁴√2c³\nES DE: ', (5*(x**3)*(y**2))/((2*c**3)**0.25))