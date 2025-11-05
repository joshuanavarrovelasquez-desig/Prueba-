d={'python':1991,'c':1972,'java':1996}
print(d['python'])
d['elixir']=2011
print(d)

d={'python':1991,'c':1972,'java':1996}
d['elixir']=2011
d['python']=3000
print(d)

del d['c']
print(d)