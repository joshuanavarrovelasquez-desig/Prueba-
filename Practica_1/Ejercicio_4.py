r1=float(input('Ingrese el valor de resistencia 1'))
r2=float(input('Ingrese el valor de resistencia 2'))
def rs_y_rp(r1,r2):
    re_s=r1+r2
    re_p=(r1*r2)/(r1+r2)
    return re_s,re_p
serie,paralelo=rs_y_rp(r1,r2)
print(f'Resistencia en serie es :{serie}')
print(f'Resistencia en paralelo es :{paralelo}')