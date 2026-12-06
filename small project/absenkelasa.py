import random

# from numpy import append
datanama=[]

while True:
    nama=input('masukan nama: ')
    datanama.append(nama)
    decide=input('apakah ingin menambahkan nama lagi? (y/n): ')
    if decide=='n':
        break
    elif decide=='y':
        continue

datasetting=['tampilkan nama','buat kelompok','selesai']

while True:
    for index,i in enumerate(datasetting):
        print(f'{index+1}.{i}')
    pilih=int(input('masukan pilihan:'))
    hasil=datasetting[pilih-1]
    if hasil==datasetting[0]:
        dataurut=['sesuai abjad','sesuai inputan']
        for index,i in enumerate(dataurut):
            print(f'{index+1}.{i}') 
        pilihu=int(input('masukan pilihan urut:'))
        hasilu=dataurut[pilihu-1]
        if hasilu==dataurut[0]:
            dataabissort=sorted(datanama)
            for index,i in enumerate(dataabissort):
                print(f'{index+1}.{i}')

        elif hasilu==dataurut[1]:
            for index,i in enumerate(datanama):
                print(f'{index+1}.{i}')

    elif hasil==datasetting[1]:
        jumlahkelompok=int(input('masukan jumlah kelompok:'))
        if len(datanama)%jumlahkelompok==0:
           datakelompok={}
           datasalinnama=datanama.copy()
           for i in range(jumlahkelompok):
               datakelompok['kelompok '+str(i+1)]=[]
               for x in range(len(datanama)//jumlahkelompok):
                   randomnama=random.choice(datasalinnama)
                   datakelompok['kelompok '+str(i+1)].append(randomnama)
                   datasalinnama.remove(randomnama)
                   if len(datakelompok['kelompok '+str(i+1)])==len(datanama)//jumlahkelompok:
                       break
            
           for i in range(jumlahkelompok):
               print(f'kelompok {i+1}')
               for index,x in enumerate(datakelompok['kelompok '+str(i+1)]):
                   print(f'{index+1}.{x}')

            
                


 
