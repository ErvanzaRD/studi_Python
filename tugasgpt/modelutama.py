import math
class mahasiswa:
    def __init__(self):
        self.datam={'Ervanza':[50426272,'1IA01',"Python"]}
        for index,i in enumerate(list(self.datam.items())):
            print(f'{index+1}|{i[0]}|{i[1][0]}|{i[1][1]}|{i[1][2]}')

    def tambah(self,nama,npm,kelas_m,focus_language):
        self.nama=nama
        self.datam[nama]=[npm,kelas_m,focus_language]
        print(f'data mahasiswa atas nama {self.nama} berhasil ditambhakan')

    def hapus(self,nama):
        self.nama=nama
        del self.datam[nama]
        print(f'data mahasiswa atas nama {self.nama} berhasil dihapus')

    def tampil(self):
        for index,i in enumerate(list(self.datam.items())):
            print(f'{index+1}|{i[0]}|{i[1][0]}|{i[1][1]}|{i[1][2]}')

class dosen:
    def __init__(self):
        self.datad={'Ahmad':['Python']}
        for index,i in enumerate(list(self.datad.items())):
            print(f'{index+1}|{i[0]}|{i[1][0]}')

    def tambah(self,nama,focus_language):
        self.datad[nama]=[focus_language]
        self.nama=nama
        print(f'data dosen atas nama {self.nama} berhasil ditambhakan')

    def hapus(self,nama):
        self.nama=nama
        del self.datad[nama]
        print(f'data dosen atas nama {self.nama} berhasil dihapus')

    def tampil(self):
        for index,i in enumerate(list(self.datad.items())):
            print(f'{index+1}|{i[0]}|{i[1][0]}')

class kelas:
    def __init__(self,m,d):
        self.datad=d.datad
        self.datam=m.datam
        self.data={nama:[] for nama in list(self.datad.keys())}

    def pembagian_kelas(self):
        for d in list(self.datad.keys()):
            for m in list(self.datam.keys()):
                if self.datad[d][0]==self.datam[m][2]:
                    self.data[d].append(m)
        

        for index,i in enumerate(list(self.data.items())):
            print(f'{index+1}|{i[0]}|{i[1]}')


m=mahasiswa()
d=dosen()
while True:
    daftar=['data mahasiswa','data dosen','pembagian kelas','exit']
    print(f'{'no':^3s}|{'daftar menu':<15s}')
    for index,i in enumerate(daftar):
        print(f'{index+1:^3d}|{i:<15s}')

    choice=int(input('masukan pilihan menu:'))
    if choice==1:
        m
        menu=['tambah data mahasiswa','hapus data mahasiswa','kembali']
        print(f'{'no':^3s}|{'menu':<25s}')
        for index,i in enumerate(menu):
            print(f'{index+1:^3d}|{i:<25}')
        choice2=int(input('masukan pilihan menu:'))
        if choice2==1:
            nama=input('masukan nama mahasiswa:')
            npm=int(input('masukan npm mahasiswa:'))
            kelas_m=input('masukan kelas mahasiswa:')
            focus_language=input('masukan focus language mahasiswa:')
            m.tambah(nama,npm,kelas_m,focus_language)
            m.tampil()

        elif choice2==2:
            nama=input('masukan nama mahasiswa:')
            m.hapus(nama)
            m.tampil()
        elif choice2==3:
            continue

    elif choice==2:
        d
        menu=['tambah data dosen','hapus data dosen','kembali']
        print(f'{'no':^3s}|{'menu':<25s}')
        for index,i in enumerate(menu):
            print(f'{index+1:^3d}|{i:<25s}')
        choice2=int(input('masukan pilihan menu:'))
        if choice2==1:
            nama=input('masukan nama dosen:')
            focus_language=input('masukan focus bahasa dosen: ')
            d.tambah(nama,focus_language)
            d.tampil()
        elif choice2==2:
            nama=input('masukan nama dosen:')
            d.hapus(nama)
            d.tampil()
        elif choice2==3:
            continue
        
        
    elif choice==3:

        k=kelas(m,d)
        k.pembagian_kelas()
        

    elif choice==4:
        print('terimakasih telah mengguanakan program ini')
        break
