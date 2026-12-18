data=[1,2,3,4,5]
for i in data:
    if i==5:
        print(i)
        continue
    print(i,end='-')

data=[(1,2),(3,4)]
for (a,b) in data:
    print(a,b)


tambah= lambda a,b:a+b
print(tambah(11,23))

angka=[1,2,3,4,5]
pangkat= list(map(lambda x: x**2, angka))
print(pangkat)



faktor=5
hasil=1
for i in range(faktor):
    hasil=hasil*(i+1)

print(hasil)


a=0
b=1
fibo=11
for i in range(fibo):
    c=a+b
    
    print(a+b,end=' ')
    a=b
    b=c
