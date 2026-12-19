import random
#role
bruiser=['natsu','aldous','masha','jawhead','yu zhong','kupa']
defender=['grock','hylos','terizla','atlas','barbiel','edith']
dauntless=['balmond','lapu-lapu','uranus','lolita','johnson','hilda']
weapon_master=['thamuz','lapu-lapu','argus','cici','Erza','leomord']
deadeye=['wendy','irithel','miya','bruno','kimmy','melissa']
swiftblade=['ling','leo','yin-sun-shin','karina','gray','fanny']
stargazer=['nana','juvia','selena','mathilda','valir','eudora']
phasewarper=['harley','kadita','popol']
mage=['kadita','valentina','pharsa','lucy','zhuxin','vale']
scavenger=['sora','angela','helcurt']

#faction
echomancer=['thamuz','harley','vale','selena','sora','johnson']
spectre=['valentina','hilda','atlas','jawhead','yin-sun-shin','mathilda']
fairy_tale=['natsu','juvia','wendy','gray','erza','lucy']
titan=['grock','balmond','pharsa','argus','helcurt','bruno']
frostrider=['leo','barbiel','kupa','leomord','irithel','popol']
starbelle=['edith','cici','fanny','lolita','zhuxin','miya']
dawnbringer=['yu zhong','terizla','eudora','angela','karina','lapu-lapu']
dragon_slayer=['ling','kimmy','valir','masha']
shadeweaver=['melissa','hylos','kadita']
mistbender=['nana','uranus','aldous']

dsb5=['balmond','terizla','popol','valentina','thamuz']
dsb1=['cici','uranus','angela','grock']

b1=['angela','cici','grock','jawhead','leo','uranus','vale','wendy']*25
b2=['harley','helcurt','hylos','irithel','juvia','lapu-lapu','masha','miya','selena','yin-sun-shin','zhuxin']*21
b3=['aldous','barbiel','bruno','edith','erza','hilda','johnson','kadita','karina','kupa','mathilda','valir']*18
b4=['argus','atlas','eudora','gray','kimmy','leomord','ling','lolita','lucy','pharsa','sora','yu zhong']*15
b5=['balmond','fanny','melissa','nana','natsu','popol','terizla','thamuz','valentina']*9
alhero=b1+b2+b3+b4+b5

b7=(['alpha']*16)


yourhero=[]


slot1=random.choice(alhero)
slot2=random.choice(alhero)
slot3=random.choice(alhero)
slot4=random.choice(alhero)
slot5=random.choice(alhero)
menu_hero=[slot1,slot2,slot3,slot4,slot5]

while True:
    menu=['store','match']
    for index,i in enumerate(menu):
        print(f'{index+1:3d}.{i}')

    pilih=int(input('masukan angka menu: '))

    if pilih==1:
        while True:
            while True:
        
                print(menu_hero)
    
                decision=input('ingin ambil hero? ')
                if decision=='y':
                    decision2=int(input('ambil hero berdasarkan angka: '))
                    if menu_hero[decision2-1]==None:
                        continue
                    hero=menu_hero[decision2-1]
                    yourhero.append(hero)
                    print('heromu = ',yourhero)


                    #role
                    sinergibruiser=0
                    sinergidefender=0
                    sinergidauntless=0
                    sinergiweapon_master=0
                    sinergideadeye=0
                    sinergiswiftblade=0
                    sinergistargazer=0
                    sinergiphasewarper=0
                    sinergimage=0
                    sinergiscavenger=0
                    
                    #faction
                    sinergiechomancer=0
                    sinergispectre=0
                    sinergifairy_tale=0
                    sinergititan=0
                    sinergifrostrider=0
                    sinergistarbelle=0
                    sinergidawnbringer=0
                    sinergidragon_slayer=0
                    sinergishadeweaver=0
                    sinergimistbender=0


                    for i in set(yourhero):
                        if i in bruiser:
                            sinergibruiser+=1
                        if i in defender:
                            sinergidefender+=1
                        if i in dauntless:
                            sinergidauntless+=1
                        if i in weapon_master:
                            sinergiweapon_master+=1
                        if i in deadeye:
                            sinergideadeye+=1
                        if i in swiftblade:
                            sinergiswiftblade+=1
                        if i in stargazer:
                            sinergistargazer+=1
                        if i in phasewarper:
                            sinergiphasewarper+=1
                        if i in mage:
                            sinergimage+=1
                        if i in scavenger:
                            sinergiscavenger+=1
                        if i in echomancer:
                            sinergiechomancer+=1
                        if i in spectre:
                            sinergispectre+=1
                        if i in fairy_tale:
                            sinergifairy_tale+=1
                        if i in titan:
                            sinergititan+=1
                        if i in frostrider:
                            sinergifrostrider+=1
                        if i in starbelle:
                            sinergistarbelle+=1
                        if i in dawnbringer:
                            sinergidawnbringer+=1
                        if i in dragon_slayer:
                            sinergidragon_slayer+=1
                        if i in shadeweaver:
                            sinergishadeweaver+=1
                        if i in mistbender:
                            sinergimistbender+=1

                        if sinergibruiser==2:
                            print(f'bruiser = \x1b[30m {sinergibruiser} \x1b[0m')

                    
                    
                    alhero.remove(hero)
                    menu_hero[decision2-1]=None
    
                elif decision=='n':
                    break

            refresh=input('ingin refresh? ')
            if refresh=='y':
                slot1=random.choice(alhero)
                slot2=random.choice(alhero)
                slot3=random.choice(alhero)
                slot4=random.choice(alhero)
                slot5=random.choice(alhero)
                menu_hero=[slot1,slot2,slot3,slot4,slot5]
                continue

            elif refresh=='n':
                break

    

                
    
                    
                    



