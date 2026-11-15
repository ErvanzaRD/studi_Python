print(f'{'a':^5}|{'b':^5}|{'a.b':^5}')
for a in [0,1]:
    for b in [0,1]:
        hasil=a & b
        print(f'{a:^5}|{b:^5}|{hasil:^5}')


print('\n')
print(f'{"a":^5}|{"b":^5}|{"a+b":^5}')
for a in [0,1]:
    for b in [0,1]:
        hasil=a|b
        print(f'{a:^5}|{b:^5}|{hasil:^5}')

print('\n')
print(f'{'a':^5}|{'(-a)'}')
for a in [0,1]:
    hasil=not a
    print(f'{a:^5}|{hasil:^5}')


#f(x)=a'.(b+c) a=c=0 b=1

def f(a,b,c):
    return (not a) & (b | c)

a=0
b=1
c=0
hasil=f(a,b,c)
print(hasil)

#f(x)=xyz+x'y+y'z x=z=1 y=0
def f(x,y,z):
    return (x and y and z) | ((not x)and y) | ((not y)and z)

x=1
z=1
y=0
hasil=f(x,y,z)
print(hasil)