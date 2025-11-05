print('Hola')
a = int(input('Ingresa el primer número: '))
b = int(input('Ingresa el segundo número: '))
operacion = input('Ingrese qué operación aritmética usará (+, -, *, /): ')
def calculadora(a, b, operacion):
    if operacion == '+':
        return a + b
    elif operacion == '-':
        return a - b
    elif operacion == '*':
        return a * b
    elif operacion == '/':
        if b == 0:
            return 'Error: No se puede dividir por cero.'
        return a / b
    else:
        return 'Error: Operador no válido.'
resultado = calculadora(a, b, operacion)
