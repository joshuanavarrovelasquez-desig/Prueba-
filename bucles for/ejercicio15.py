pregunta=input('Desea hallar el promedio? (si/no)')
while pregunta == 'si':
    alumno=input('Ingrese nombre del alumno :')
    n1=int(input('Ingrese nota 1')) 
    n2=int(input('Ingrese nota 2'))
    n3=int(input('Ingrese nota 3'))
    promedio = (n1 + n2 + n3) / 3
    print('*' * 35)
    print(f'El promedio del alumno {alumno} es: {promedio:.2f}')
    print('*' * 35)    
    if promedio >= 13:
        print("Estado: APROBADO ")
    else:
        print("Estado: DESAPROBADO")
    print('*' * 40)
    pregunta = input('¿Desea hallar el promedio de otro alumno? (si/no): ')