cliente = input("Ingrese el nombre del cliente: ")
while True:
    dni=input('Ingrese el DNI  del cliente (8digitos) :')
    if dni.isdigit() and len(dni)==8:
        break
    else:
        print('El DNI debe tener 8 digitos numericos ')
subtotal=0
while True:
    try:
        produc=input('Ingrese la descripcion del producto :')
        cantid=int(input(f'Ingrese la cantidad de {produc}' ' :'))
        p_uni=float(input(f'Ingrese el precio unitario de {produc}' '(S/:) :'))
        m_producto=cantid*p_uni
        subtotal=cantid*p_uni
        print(f'Monto producto (S/ :{m_producto:.2f} | Subtotal acumulado (S/) :{subtotal:.2f}')
    except ValueError:
        print('Error: Ingrese solo valores numéricos válidos para cantidad y precio.\n')
    continuar=input('Desea continuar ? (S/N) :').strip().upper()
    if continuar != 'S':
        break
igv=subtotal*0.18
total=subtotal+igv
print("\n\n====================================================")
print("             BOLETA COMERCIAL PANPERU ")
print("====================================================")
print(f"Cliente : {cliente}")
print(f"DNI     : {dni}")
print("----------------------------------------------------")
print(f'Subtotal neto de productos: S/ {subtotal:>8.2f}')
print(f'IGV (18%): S/{igv:>8.2f}')
print(f'Total a pagar: S/ {total:>8.2f}')
print("----------------------------------------------------")
print(f'Total bruto a pagar:S/ {total:>8.2f}')
print("====================================================")