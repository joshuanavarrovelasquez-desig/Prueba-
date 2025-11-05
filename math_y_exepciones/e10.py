f = None
try:
    f = open("D:\\archivoejemplo.txt", "w")  # ← 'w' crea o sobreescribe el archivo
    f.write('Linea de prueba dentro del archivo.')
except Exception as e:
    print('Algo pasó al intentar abrir el archivo:', e)
finally:
    if f:
        f.close()

