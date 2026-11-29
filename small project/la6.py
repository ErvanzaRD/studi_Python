def selection_sort(data):
    indexa = 0
    while indexa < len(data):
        datapilih = data[indexa:]
        terkecil = min(datapilih)
        index_terkecil = data.index(terkecil, indexa)
        if index_terkecil != indexa:
            data[indexa], data[index_terkecil] = data[index_terkecil], data[indexa]
        indexa += 1
    return data

data = [64,25,12,22,11]
hasil = selection_sort(data)
print(f'hasil awal: {data}')
print(f'Hasil akhir: {hasil}')