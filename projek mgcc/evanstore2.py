print('Evan Market')

stuff={
    '1':['iPad',10000000],
    '2':['iPhone',8000000],
    '3':['Macbook',15000000],
    '4':['Airpods',2000000],
    '5':['Apple Watch',5000000],
    '6':['pencil pad',1500000],
    '7':['keyboard',3000000],
    '8':['case iPad',1000000],
    '9':['case iPhone',800000],
}

print(f'{'kode':^8s}| {'nama':^15s} | {'harga':^8s}')
for index,i in enumerate(stuff):
    print(f'{index+1:^7d} | {stuff[i][0]:^15s} | {stuff[i][1]:^8,.0f}')

print('\n\n')
barangyangdibeli=[]
while True:
    kode=input('masukan kode barang yang ingin dibeli= ')
    barangyangdibeli.append(stuff[kode])



    print(f'{"no":^7s} | {"nama":^15s} | {"harga":^8s}')
    for index,i in enumerate(barangyangdibeli):
        print(f'{index+1:^7d} | {i[0]:^15s} | {i[1]:^8,.0f}')
    print(f'{'total harga':^25s} | {sum([i[1] for i in barangyangdibeli]):^8,.0f}')

    keputusan=input('apakah ingin membeli lagi? (y/n)=')
    if keputusan=='n':
        break
    else:
        continue

print(f'maka harga yang harus dibayar = {sum([i[1] for i in barangyangdibeli]):,.0f}')



