usuario = input("Ingrese su usuario: ")
direccion = input("Ingrese su dirección: ")
telefono = input("Ingrese su teléfono: ")
productos = []
while True:
    producto = input("Ingrese su producto: ")
    precio = float(input("Ingrese su precio unitario: "))
    item = { "Producto": producto,"Precio": precio}
    productos.append(item)
    respu = input("¿Desea continuar? (S/N): ").upper()
    if respu == "N":
        break
print("\n===============================================")
print("               BOLETA DE COMPRA")
print("===============================================")
print(f"Cliente   : {usuario}")
print(f"Dirección : {direccion}")
print(f"Teléfono  : {telefono}")
print("-----------------------------------------------")
print("N° | Producto              | Precio (S/)")
print("-----------------------------------------------")
total = 0
for i, item in enumerate(productos, start=1):
    print(f"{i:<2} | {item['Producto']:<20} | {item['Precio']:.2f}")
    total += item["Precio"]
print("-----------------------------------------------")
print(f"TOTAL A PAGAR: S/ {total:.2f}")
print("===============================================")