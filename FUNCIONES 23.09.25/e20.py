def indeterminados_nombres(**kwargs) :
    for kwarg in kwargs:
        print(kwarg,'=>',kwargs[kwarg])
indeterminados_nombres(n=5, c='hola',l=[1,2,3,4,5])