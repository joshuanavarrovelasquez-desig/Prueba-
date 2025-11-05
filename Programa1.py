#INTERPRETAMOS LA FORMULA 
print(f'El problema es         a³b\n'
      '                      -----  -  √12d⁴\n'
      '                       2ab²\n')
#PEDIMOS UN VALOR PARA LAS 3 VARIABLES 
a:float=float(input('Asignale un valor a A: '))
b:float=float(input('Asignale un valor a B: '))
d:float=float(input('Asignale un valor a D: '))
print(f'El reultado esw :  ', 
(((a**3*b)/(2*a*b**2))-((12*d**4)**0.5)))