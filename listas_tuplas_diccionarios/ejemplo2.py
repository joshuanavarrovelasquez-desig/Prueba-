lenguajes=['python','java','c','c++']
print(lenguajes[0])
print(lenguajes[1])
lenguajes[1]='Rust'
print(lenguajes)
#remover
del lenguajes[1]
print(lenguajes)
#insertar o agregar 
lenguajes.insert(1,'Elixir')
print(lenguajes)
lenguajes.insert(3,'Joshua')
print(lenguajes)
lenguajes.append('haskell'),lenguajes.append('Messi'),lenguajes.append('Neymar')
print(lenguajes)