import math
def calcular_altura_maxima(vo):
    g = 9.81
    H = math.pow(vo, 2) / (2 * g)
    return H
def main():
    vo = float(input("Ingrese la velocidad inicial (m/s): "))
    altura = calcular_altura_maxima(vo)
    print(f"La altura máxima es: {altura:.3f} m")
main()  