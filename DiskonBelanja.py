harga = float(input("Masukan harga total belanjaan:Rp."))

if (harga >= 500000):
    diskon = harga * 20/100
    total = harga - diskon
    print(f"Harga yang harus anda bayar:Rp.{total}")

elif(harga >= 250000):
    diskon = harga * 10/100
    total = harga - diskon
    print(f"Harga yang harus dibayar:Rp.{total}")

else:
    print(f"Harga yang harus dibayar:Rp.{harga}")
