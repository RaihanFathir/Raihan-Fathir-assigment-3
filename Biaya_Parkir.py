Lama_Parkir = float(input("Berapa lama waktu parkir(Dalam satuan jam)? "))

Biaya_2_Jam_Awal = 5000

if (Lama_Parkir >= 2):
    awal = Lama_Parkir - 2
    biaya = Biaya_2_Jam_Awal + (awal * 3000)
    print()
    print(f"Biaya parkir sebesar:Rp.{biaya:.0f}")
    print()

else:
    print()
    print(f"Biaya parkir sebesar:Rp.{Biaya_2_Jam_Awal:.0f}")
    print()