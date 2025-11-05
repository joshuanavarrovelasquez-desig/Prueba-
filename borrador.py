print("===============================================")
print("            Elija una de estas opciones        ")
print("               de comida                        ")
print("===============================================")
print("(1): Hamburguesa para 2")
print("(2): Woks chinos para 2")
print("(3): Hamburguesa y Woks chinos")
print("===============================================")

r = int(input('Ingrese su elección: '))

h = 25
wc = 30

while r > 3 or r < 0:
    print("***********************************************")
    print("¡Por favor! Ingrese una cantidad válida")
    print("***********************************************")
    r = int(input('Ingrese su elección nuevamente (1)(2)(3): '))

if r == 1:
    print("===============================================")
    print(f'Usted ha seleccionado 2 hamburguesas. El precio a pagar es de: S/{h*2} soles')
    print("===============================================")
elif r == 2:
    print("===============================================")
    print(f'Usted ha seleccionado 2 woks chinos. El precio a pagar es de: S/{wc*2} soles')
    print("===============================================")
elif r == 3:
    print("===============================================")
    print(f'Usted ha seleccionado Hamburguesa y Woks chinos. El total a pagar es de: S/{h+wc} soles')
    print("===============================================")
