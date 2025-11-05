añoactual=int(input('ingrese el año :'))
if (añoactual%4==0 and añoactual %100 != 0) or (añoactual % 400 ==0):
    print('el año es bisiesto')
else:
    print('el año no es bisiesto')

