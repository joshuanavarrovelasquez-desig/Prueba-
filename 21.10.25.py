def nom_empleado():
    while True:
        try:
            nombre = input('Ingrese su nombre de empleado: ')
            if not nombre.isalpha():
                raise ValueError('Solo debe ingresar letras .')
            break
        except ValueError  :
            print('Error: Valor no válido.')
    while True:
        try:
            clave = int(input('Ingrese clave de departamento (1-3): '))
            if clave not in (1, 2, 3):
                raise ValueError('Debe ser 1, 2 o 3.')
            break
        except ValueError :
            print('Error: Valor no válido.')
    while True:
        try:
            año_serv = int(input('Ingrese años de servicio: '))
            if año_serv < 0:
                raise ValueError("Los años no pueden ser negativos.")
            break
        except ValueError as e:
            print("Error:", e)
    return nombre, clave, año_serv
def calcular_vacaciones(clave, años):
    reglas = {
        1: [(1, 6), (2, 14), (7, 20)],   
        2: [(1, 7), (2, 15), (7, 22)],  
        3: [(1, 10), (2, 20), (7, 30)]   
    }
    if clave not in reglas:
        return 0
    if años == 1:
        return reglas[clave][0][1]
    elif 2 <= años < 7:
        return reglas[clave][1][1]
    else:
        return reglas[clave][2][1]

nombre, clave, años = nom_empleado()
dias = calcular_vacaciones(clave,años)
print(f"\nEmpleado: {nombre} | Clave: {clave}| Años de servicio: {años}| Usted tiene derecho a {dias} de vacaciones ")