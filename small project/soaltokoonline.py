# toko={
#     'a':['kulkas',5000000],
#     'b':['sofa',7000000],
#     'c':['TV',11000000],
#     'd':['AC',4000000],
#     'e':['mesin cuci',2500000],
#     'f':['dispenser',1200000],
#     'g':['kasur',3900000]
# }
toko=[['kulkas',5000000],['sofa',7000000],['TV',11000000],['AC',4000000],['mesin cuci',2500000],['dispenser',1200000],['kasur',3900000]]

databelanja=[]

print(f'{'kode':^5s}|{'barang':^12}|{'harga':^12}')
print('-----------------------------')
for index,i in enumerate(toko):
    print(f'{index+1:^5d}|{i[0]:^12}|{i[1]:^12}')

while True:
    kode=int(input('masukan kode belanja = '))
    belanja=toko[kode-1]
    databelanja.append(belanja)

    print(f'{'no':^3s}|{'barang':^12}|{'harga':^12}') 
    for index,i in enumerate(databelanja):
        print(f'{index+1:^3d}|{i[0]:^12}|{i[1]:^12}')
        

    decision=input('lanjut? ')
    if decision=='y':
        continue
    elif decision=='n':
        break

print(f'{'no':^3s}|{'barang':^12}|{'harga':^12}') 

total=0

for index,i in enumerate(databelanja):
    print(f'{index+1:^3d}|{i[0]:^12}|{i[1]:^12}')
for i in databelanja:
    total+=i[1]
print('\n')
print(f'total semua barang = {total}')


status=input('member or non-member? ')
print(status)
if status=='m':
    if total>=17000000:
        total=total-total*10/100
    elif total>=8500000:
        total=total-total*5/100

elif status=='n':
    if total>=12500000:
        total=total-total*5/100

logistik=input('memakai kurir atau ambil sendiri?(k/s) ')
if logistik=='k':
    tipe=input('tipe(reguler(r)/express(e)/same day(sd)) = ')
    if tipe=='r':
        total+=50000
    elif tipe=='e':
        total+=75000
    elif tipe=='sd':
        total+=100000
elif logistik=='s':
    total+=0

print(f'maka total pembayaran = {total}')
        


