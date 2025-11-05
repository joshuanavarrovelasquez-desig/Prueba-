print('\nDONACION A UNA EMPRESA ') 
dinero_donado = int(input(" Ingrese cantidad de  dinero donado :"))
Producción=0.25 * dinero_donado
Soporte=0.20 * dinero_donado
pro_y_sopor=Producción+Soporte 
Marketing= 0.15 *pro_y_sopor
marq_y_soport=Marketing+Soporte
Contabilidad = 0.40 *marq_y_soport
Recursos_Humanos = dinero_donado -(Producción+Soporte+Marketing+Contabilidad)
print( "\nel area de produccion es : ", str( Producción),"Soles", 
      "\nel area de soporte  es : ", str(Soporte), "Soles" ,
      '\nel area de  marketing es :' , str (Marketing), 'Soles', 
      '\nel area de  contabilidad es :', str(Contabilidad),'Soles',
      '\nel area de  recursos humanos es :', str(Recursos_Humanos),'Soles')