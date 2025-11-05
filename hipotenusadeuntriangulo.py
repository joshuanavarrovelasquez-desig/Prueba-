print('\nHipotenusa de un triangulo rectangulo con pitagoras \n') 
a= float(input(" ingrese valor de cateto opuesto  :  en (cm)"))
b = float(input(" Ingrese valor de cateto adyacente : en (cm)" ))
print('\nAhora hallaremos la hipotenusa de los valores ingresados de ambos catetos : \n' , 
      'Formula=     H=c²*c²') 
pitagoras1=(a**2)+(b**2)
pitagoras=pitagoras1**(1/2)
print( "\nLA HIPOTENUSA EN ESTE CASO DE UN  TRIANGULO RECTANGULO ES : ", str( pitagoras),"cm²")