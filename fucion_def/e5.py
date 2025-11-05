def multi(num):
    if num >0:
        res=list(range(num,num*10+1,num))
        return res
    else:
        return
n= int(input('introduce un numero enter: '))
r=multi(n)
print(r)