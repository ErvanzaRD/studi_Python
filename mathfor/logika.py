#p-->q
def implikasi(p,q):
    return (not p) or q

for p in [True,False]:
    for q in [True,False]:
        hasil=implikasi(p,q)
        print(f'{p}-->{q}={hasil}')



#invers,konvers,kontraposisi

print(f'p|q|implikasi|invers|konvers|kontraposisi')
for p in [True,False]:
    for q in [True,False]:
        implikasi_hasil=implikasi(p,q)
        invers=implikasi(not p,not q)
        konvers=implikasi(q,p)
        kontraposisi=implikasi(not q,not p)
        print(f'{p}|{q}|{implikasi_hasil}|{invers}|{konvers}|{kontraposisi}')

print(f'p|q|p n q|p v q|p xor q|p<-->q')
for p in [True,False]:
    for q in [True,False]:
        andd=p and q
        orr= p or q
        xor =(p or q) and not(p and q) 
        biim=not ((p or q) and not(p and q))
        print(f'{p}|{q}|{andd}|{orr}|{xor}|{biim}')
