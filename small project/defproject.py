def angka(a,i=1):
    if a>=i:
        angka(a,i+1)

        print(i)

angka(1)

def angka(a,i=1):
    if a>=i:
        angka(a,i+1)

    print(i)

angka(1)


def laporan(nama,matkulkesukaan,hobby,kuliah='gunadarma'):
    '''fungsi ini untuk biodata mahasiswa'''
    print(f'nama saya {nama}, saya suka dengan matkul {matkulkesukaan}, selain itu hobby saya {hobby}, oh ya saya kuliah di {kuliah}')

laporan('ervan','mtk','emce gege','waseda uni')
laporan('ervan','mtk','emce gege')

# def mpruy():
#     print('hello')

#     mpruy()
# mpruy()
a=2
b=2
try:
    for i in range(str(a)):
        print('o')
except :
    print('gagal')


a=3
if a==3:
    pass

if a>0:
    print('wow')


