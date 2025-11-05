import math
import os
os.system('cls')
palabra= input("Ingrese alguna palabra: ")
i= 1
while i <= len(palabra):
    print(palabra[:i].upper())
    i += 1