# class hewan:
#     def kucing(self,merek):
#         return f'kucing merek {merek}'

# h=hewan()
# print(h.kucing('persia'))
# print(hewan.kucing(h,'persia'))


# class student:
#     def __init__(self,nama,nilai):
#         self.nama=nama
#         self.nilai=nilai

# #x=student('ervanza',90)    #=Student.__init__(x, 'Ervanza', 90)
# x=student.__new__(student)
# student.__init__(x, 'Ervanza', 90)
# print(x.nama)
# print(x.nilai)




# class bank:
#     def __init__(self,bank):
#         self.__saldo=bank

# s=bank(100000)
# print(s._bank__saldo)


# #tugas
# class mahasiswa:
#     def __init__(self,nama,nilai):
#         self.nama=nama
#         self.__nilai=nilai

#     def get_nilai(self):
#         return self.__nilai

# n=mahasiswa('tsubasa',90)
# print(n.get_nilai())




# # Buat class Bank dengan ketentuan:
# # 1. Atribut __saldo bersifat private.
# # 2. Saldo awal adalah 100000.
# # 3. Buat method lihat_saldo() untuk melihat saldo.
# # 4. Buat method tambah_saldo(jumlah) untuk menambahkan saldo.
# # 5. Saldo tidak boleh menjadi negatif.

# class bank:
#     def __init__(self):
#         self.__saldo=100000

#     def lihat_saldo(self):
#         return self.__saldo

#     def tambahkan_saldo(self,masuk):
#         return self.__saldo+masuk

# s=bank()
# print(s.lihat_saldo())

# s=bank()
# print(s.tambahkan_saldo(150000))





# # Tugas 3 — Class Produk
# # Buat class Produk dengan ketentuan:
# # 1. Atribut nama bersifat public.
# # 2. Atribut __harga bersifat private.
# # 3. Buat method get_harga() untuk mengambil harga.
# # 4. Buat method set_harga() untuk mengubah harga.
# # 5. Harga harus lebih besar dari 0.

# class produk:
#     def __init__(self,nama):
#         self.nama=nama
#         self.__harga=50000

#     def get_harga(self):
#         return self.__harga

#     def set_harga(self,baru):
#          self.__harga=baru
#          return self.__harga

# n=produk('tas')
# print(n.nama)

# n=produk('tas')
# print(n.get_harga())

# n=produk('tas')
# print(n.set_harga(150000))






# # Tugas 1 — Suara Hewan
# # Buat:
# # 1. Class Kucing dengan method suara().
# # 2. Class Anjing dengan method suara().
# # 3. Kedua method memiliki nama sama, tetapi output berbeda.
# # 4. Buat objek masing-masing dan panggil method-nya

# class kucing:
#     def suara(self):
#         return 'meong'
    
# class anjing:
#     def suara(self):
#         return 'guk guk'

# k=kucing()
# print(k.suara())

# a=anjing()
# print(a.suara())






# # Tugas 2 — Kendaraan
# # Buat:
# # 1. Class Mobil dengan method berjalan(), output "Mobil berjalan di jalan raya".
# # 2. Class Kapal dengan method berjalan(), output "Kapal berjalan di laut".
# # 3. Simpan kedua objek dalam satu list.
# # 4. Gunakan perulangan for untuk memanggil method berjalan().

# data=[]
# class mobil:
#     def berjalan(self):
#         self.mobil='mobil berjalan dijalan raya'
#         data.append(self.mobil)
#         return self.mobil
    

# class kapal:
#     def berjalan(self):
#         self.kapal='kapal berjalan di laut'
#         data.append(self.kapal)
#         return self.kapal

# m=mobil()
# print(m.berjalan())
# m=kapal()
# print(m.berjalan())


# # class mobil:
# #     def berjalan(self):
# #         print('Mobil berjalan di jalan raya')

# # class kapal:
# #     def berjalan(self):
# #         print('Kapal berjalan di laut')

# # kendaraan = [mobil(), kapal()]

# # for i in kendaraan:
#     i.berjalan()


class hewan:
    def kucing(self,mkucing):
        print(f'{mkucing} adalah salah satu merek kucing')

h=hewan()
print(h.kucing('persia'))



class mahasiswa:
    def __init__(self,nama,npm):
        self.nama=nama
        self.npm=npm

    def identitas(self):
        print(f'nama saya {self.nama} dengan npn {self.npm}')

m=mahasiswa('Ervanza',50426272)
print(m.identitas())   


class car:
    def __init__(self,brand):
        print(f'sebuah mobil merek {brand}')

c=car('toyota')
print(c)



data=[]
class mahasiswa:
    def __init__(self,nama,npm,major):
        self.nama=nama
        self.npm=npm
        self.major=major

    def tabel(self):
        datamhssw=[self.nama,self.npm,self.major]
        data.append(datamhssw)

    def show(self):
        for index,i in enumerate(data):
            print(f'{index+1:^3d}|{i[0]:^10s}|{i[1]:^10d}|{i[2]:^10s}')

m1=mahasiswa('Ervanza',50426272,'informatika')
m1.tabel()
m2=mahasiswa('vino',50426079,'informatika')
m2.tabel()
m1.show()


class persegipanjang:
    def __init__(self,panjang,lebar):
        self.panjang=panjang
        self.lebar=lebar

    def luas(self):
        return (f'luas --> {self.panjang}*{self.lebar}={self.panjang*self.lebar}')

    def keliling(self):
        return (f'luas --> 2*({self.panjang}+{self.lebar})={2*self.panjang+2*self.lebar}')

pp=persegipanjang(10,5)
print(pp.luas())
print(pp.keliling())





class bank:
    def __init__(self,nama):
        self.nama=nama
        self.saldo=100000


    def menabung(self,tabung):
        self.tabung=tabung
        self.saldo=self.tabung+self.saldo
        return f'saldo mu sekarang adalah = {self.saldo} setelah menabung'

    def ambil(self,ambil):
        self.ambil=ambil
        if ambil>self.saldo:
            print('saldo tidak cukup')
        else:
            self.saldo=self.saldo-self.ambil
            return f'sisa saldo adalah = {self.saldo} setelah ambil'

b1=bank('Ervanza')
nabung=int(input('masukan jumlah uang yang ingin di tabung = '))
ambil=int(input('masukan jumlah uang yang ingin di ambil = '))

print(b1.menabung(nabung))
print(b1.ambil(ambil))



class library:
    def __init__(self,nama):
        self.nama=nama
        self.buku=[]

    def tambah_buku(self,judul,penulis):
        self.judul=judul
        self.penulis=penulis
        data=[self.judul,self.penulis]
        self.buku.append(data)

    def hapus_buku(self):
        for index,i in enumerate(self.buku):
            print(f'{index+1:^3d}|{i[0]:^10s}|{i[1]:^10s}')
        
        hapus=int(input('masukan no yang dihapus = '))
        data=self.buku[hapus-1]
        self.buku.remove(data)

    def tampilkan_buku(self):
        for index,i in enumerate(self.buku):
            print(f'{index+1:^3d}|{i[0]:^10s}|{i[1]:^10s}')



b1=library('Ervanza')
print(b1.tambah_buku('laskar pelangi','unknown'))
print(b1.tambah_buku('fairy tail','unknown'))

b1.hapus_buku()
b1.tampilkan_buku()


        
        



        
        

        