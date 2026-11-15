# def cek_angka(angka):
#     if angka>0:
#         return f'{angka} adalah bilangan positif'
#     elif angka==0:
#         return f'{angka} adalah bilangan nol'
#     else:
#        return f'{angka} adalah bilangan negatif'
# angka=int(input('masukan angka = '))
# hasil=cek_angka(angka)
# print(hasil)
    

# def pengurangan(x,y):
#     return x-y
# x=int(input('masukan angka 1 = '))
# y=int(input('masukan angka 2 = '))
# print(f'hasil pengurangan = {pengurangan(x,y)}')



print('==================')
print(' menu hitung luas')
print('==================')
data=['segitiga','lingkaran','persegi panjang']
for index,i in enumerate(data):
    print(f'{index+1}. {i}')
print('==================')
    
def luas(kode):
    if kode=='1':
        print('menghitung luas segitiga')
        t=float(input('masukan tinggi = '))
        a=float(input('masukan alas = '))
        h=a*t/2
        return f'luas segitiga = {h}'           
    elif kode=='2':
        print('menghitung luas lingkaran')
        r=float(input('masukan jari-jari = '))
        h=3.14*(r**2)
        return f'luas lingkaran = {h}'
        
    elif kode=='3':
        print('menghitung luas persegi panjang')
        p=float(input('masukan panjang = '))
        l=float(input('masukan lebar = '))
        h=p*l
        return f'luas persegi panjang = {h}'
    else:
         return 'kode tidak valid'
    
while True:
        kode=input('masukan pilihan (1-3)= ')
        hasil=luas(kode)
        print(hasil)

        decide=input('ingin kembali ke menu?')
        if decide=='y':
            continue
        elif decide=='n':
            break

print('terima kasih sudah menggunakan program')


