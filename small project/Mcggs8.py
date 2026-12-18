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
b2=['harley','helcurt','hylos','irithel','juvia','lapu-lapu','masha','miya','selesa','yin-sun-shin','zhuxin']*21
b3=['aldous','barbiel','bruno','edith','erza','hilda','johnson','kadita','karina','kupa','mathilda','valir']*18
b4=['argus','atlas','eudora','gray','kimmy','leomord','ling','lolita','lucy','pharsa','sora','yu zhong']*15
b5=['balmond','bane','fanny','gatotkaca','melissa','moskov','nana','natsu','popol','terizla','thamuz','valentina']*9
alhero=b1+b2+b3+b4+b5

b7=(['alpha']*16)


yourhero=[]



while True:
    menu=['store','match']
    for index,i in enumerate(menu):
        print(f'{index+1:3d}.{i}')

    pilih=int(input('masukan angka menu: '))

    if pilih==menu[0]:
        while True:
            slot1=random.randrange(alhero)
            slot2=random.randrange(alhero)
            slot3=random.randrange(alhero)
            slot4=random.randrange(alhero)
            slot5=random.randrange(alhero)
    
            menu_hero=[slot1,slot2,slot3,slot4,slot5]
            print(menu_hero)

            decision=input('ingin ambil hero? ')
            if decision=='y':
                decision2=int(input('ambil hero berdasarkan angka: '))
                hero=menu_hero[decision-1]
                yourhero.append(hero)
                print('heromu = 'yourhero)
                alhero.remove(hero)
                

            # elif decision=="n":
    



