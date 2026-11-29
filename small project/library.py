data={
    "537":['janji',2016],
    "842":['biola',2009],
    "174":['jose mourinho art',2012]
}
while True:
    print('\n')
    print('selamat datang di perpustakaan online milikmu\n')
    menu=['cek buku','masukan buku','menghapus buku']

    for index,i in enumerate(menu):
        print(f'{index+1:^3d}| {i:<20s}|')

    pilih=int(input('pilih opsi: '))
    hasil=menu[pilih-1]
    if hasil==menu[0]:
        datasort=['berdasarkan abjad terkecil ke terbesar','berdasarkan abjad terbesar ke terkecil','berdasarkan tahun terkecil ke terbesar','berdasarkan tahun terbesar ke terkecil']
        for index,i in enumerate(datasort):
            print(f'{index+1}.{i}')
        sort=input('ingin mengurutkan berdasarkan apa:')
        if sort=='1':
           daftarjudul=[]
           for key, value in data.items():
               judul=value[0]
               daftarjudul.append(judul)

           daftarjudul.sort()
           hasilakhir={}

           for i in daftarjudul:
               for key, value in data.items():
                   if value[0]==i:
                       hasilakhir[key]=value
           print(f'{'no':^3s}|{'kode buku':^11s}|{'judul':^20s}|{'tahun terbit':^6s}')
           for index,i in enumerate(hasilakhir):
                print(f'{index+1:^3d}|{i:^11s}|{data[i][0]:<20s}|{data[i][1]:^6d}')
           

        elif sort=='2':
            daftarjudul=[]
            for key,value in data.items():
                judul=value[0]
                daftarjudul.append(judul)

            hasil=reversed(sorted(daftarjudul))
            hasilakhir={}

            for i in hasil:
                for key,value in data.items():
                    if i==value[0]:
                        hasilakhir[key]=value
            print(f'{'no':^3s}|{'kode buku':^11s}|{'judul':^20s}|{'tahun terbit':^6s}')
            for index,i in enumerate(hasilakhir):
                print(f'{index+1:^3d}|{i:^11s}|{data[i][0]:<20s}|{data[i][1]:^6d}')
               


        elif sort=='3':
            judulall=[]
            for key,value in data.items():
                judul=value[1]
                judulall.append(judul)

            hasil=sorted(judulall)
            hasilakhir={}

            for i in hasil:
                for key, value in data.items():
                    if value[1]==i:
                        hasilakhir[key]=value
            print(f'{'no':^3s}|{'kode buku':^11s}|{'judul':^20s}|{'tahun terbit':^6s}')
            for index,i in enumerate(hasilakhir):
                print(f'{index+1:^3d}|{i:^11s}|{data[i][0]:<20s}|{data[i][1]:^6d}')
            


        elif sort=='4':
            judulall=[]
            for key,value in data.items():
                judul=value[1]
                judulall.append(judul)

            hasil=reversed(sorted(judulall))
            hasilakhir={}

            for i in hasil:
                for key,value in data.items():
                    if value[1]==i:
                        hasilakhir[key]=value
            print(f'{'no':^3s}|{'kode buku':^11s}|{'judul':^20s}|{'tahun terbit':^6s}')
            for index,i in enumerate(hasilakhir):
                print(f'{index+1:^3d}|{i:^11s}|{data[i][0]:<20s}|{data[i][1]:^6d}')
            

    elif hasil==menu[1]:
        while True:
            kode=input('masukan kode buku : ')
            judul=input('masukan judul buku :')
            tahun_terbit=int(input('masukan tahun terbit :'))
            data[kode]=[judul,tahun_terbit]
            decision=input('ada lagi yang ingin ditambahkan:')
            if decision=='y':
                continue
            elif decision=='n':
                break
    
    elif hasil==menu[2]:
        while True:
            print(f'{'no':^3s}|{'kode buku':^11s}|{'judul':^20s}|{'tahun terbit':^6s}')
            for index,i in enumerate(data):
                print(f'{index+1:^3d}|{i:^11s}|{data[i][0]:<20s}|{data[i][1]:^6d}')
            datahapus=[]
            for key, value in data.items():
                kode=key
                datahapus.append(key)
            nomor=int(input('masukan no buku yang ingin dihapus :'))
            

            decision=input('apakah anda yakin: ')
            if decision=='y':
                del data[datahapus[nomor-1]]
            elif decision=='n':
                continue

            decision2=input('kembali ke menu :')
            if decision2=='y':
                break
            elif decision2=='n':
                continue


            

    
             

        



