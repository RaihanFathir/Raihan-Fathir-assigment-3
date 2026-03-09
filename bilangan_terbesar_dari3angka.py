Bilangan_1 = float(input("Masukan nilai bilangan ke satu: "))
Bilangan_2 = float(input("Masukan nilai bilangan ke dua: "))
Bilangan_3 = float(input("Masukan nilai bilangan ke tiga: "))

if(Bilangan_1 == Bilangan_2 == Bilangan_3):
    print()
    print("Semua nilai bilangan sama besar:", Bilangan_1)

elif(Bilangan_1 >= Bilangan_2 and Bilangan_1 >= Bilangan_3):
    print()
    print("Bilangan terbesar adalah:", Bilangan_1)

elif(Bilangan_2 >= Bilangan_1 and Bilangan_2 >= Bilangan_3):
    print()
    print("Bilangan terbesar adalah: ", Bilangan_2)

else:
    print()
    print("Bilangan terbesar adalah: ", Bilangan_3)