def validar_acceso():
    contra='pazyamor'
    intentos=0
    m_intentos=3
    print("---Sistema de reservas :OXAPAMPA CITY TOURS---\n")
    while intentos<m_intentos:
        contraseña=input('Ingrese la contraseña para acceder : ')
        if contra == contraseña:
            print('Bienvenido a Oxapampa city tours ')
            break
        else:
            intentos+=1
            print('Contraseña incorrecta ')
        if intentos==m_intentos:
            print('Acceso denegado fallaste en los 3 Intentos .')
validar_acceso()