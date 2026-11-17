#penarikan uang
import datetime as dt
print('\n')
print(f'\x1b[35m {'no':3s}|{'menu':4s} \x1b[0m')
menu=['cek saldo','tarik uang','setor uang','riwayat','keluar']
for index,i in enumerate(menu):
    print(f'{index+1:^4}|{i:4^}')



saldo=15000000
date=[]
print('\n')


while True:

    pilih=int(input('masukan kode(1-5) = '))
    hasil=menu[pilih-1]

    if hasil==menu[0]:
        print(f'saldo anda = {saldo:,}')
    elif hasil==menu[1]:
        print(f'saldo anda = {saldo:,}')
        ambil=int(input('masukan nominal yang ingin anda ambil = '))
        if saldo-ambil>=0 and ambil<100000000:
            saldo=saldo-ambil
            print(f'saldo terambil {ambil} dan sisa saldomu sekarang {saldo:,}')
            data=dt.datetime.now()
            date.append([data,'ambil',saldo+ambil,ambil,saldo])
            print(data)
        else:
            if saldo-ambil<0 and ambil>100000000:
                print('saldo tidak cukup dan nominal terlalu besar')
            elif saldo-ambil<0:
                print('saldo tidak cukup')
            elif ambil>100000000:
                print('nominal terlalu besar')
    elif hasil==menu[2]:
        print(f'saldo anda = {saldo:,}')
        setor=int(input('masukan nominal yang ingin anda setor = '))
        saldo=saldo+setor
        print(f'saldomu sekarang adalah = {saldo:,}')
        data=dt.datetime.now()
        date.append([data,'setor',saldo-setor,setor,saldo])
        print(data)

    elif hasil==menu[3]:
        print(f'{'no':^3s}|{'time':^26}|{'tipe':^7s}|{'saldo awal':^12}|{'jumlah':^12}|{'saldo akhir':^14}')
        for index,i in enumerate(date):
            print(f'{index:^3d}|{i[0]}|{i[1]:^7s}|{i[2]:^12,.0f}|{i[3]:^12,.0f}|{i[4]:^14,.0f}')

    elif hasil==menu[4]:
        break

    print('anda kembali ke menu')
    print('\n')
print('terima kasih telah menggunakan layanan kami')

        
print('\n')