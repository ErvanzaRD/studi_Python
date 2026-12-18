# while True:
#     print('1. sapa saya')
#     print('2. hitung kuadrat')
#     print('3. keluar')
#     decision=int(input('masukan pilihan:'))
#     if decision==1:
#         print('Hai Ervanza, semangat belajar pythonnya')    
#     elif decision==2:
#         angka=int(input('masukan angka:'))
#         print(f'hasil = {angka**2}')
#     elif decision==3:
#         print('terima kasih telah menggunakan progrma')
#         break
#     else:
#         print('pilihan salah')


print('======== PROGRAM KELULUSAN SISWA =========')
nama=input('masukana nama siswa:')
nilai=int(input('masukan nilai siswa:'))

print('hasil kelulusan')
print(f'{'nama':10s}= {nama}')
print(f'{'nilai':10s}= {nilai}')
if nilai>=75:
    print(f'{'status':10s}= lulus')
else:
    print(f'{'status':10s}= tidak lulus')


angka=int(input('masukan angka'))
data=[]
for i in range(1,angka+1):
    if i%2==0:
        print(i)
        data.append(i)
print('banyak bilangan genap=',len(data))
print('selesai')

    
