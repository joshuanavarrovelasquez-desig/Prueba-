alumnos = [
    ("Pedro", 15, 14.5),
    ("Ana", 16, 18.0),
    ("Luis", 15, 12.2),
    ("María", 17, 19.5),
    ('Joshua',18,20.10),
]
print('{:>10} | {:^5} | {:^7}'.format('Nombre','Edad','Notas'))
print('*'*9,'-+-','*'*3,'-+-','*'*10)
for nombre, edad, nota in alumnos:
 print('{:>10} | {:^5} | {:^7.2f} '.format(nombre,edad,nota))