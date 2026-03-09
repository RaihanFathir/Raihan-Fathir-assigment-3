Masukan_Detik = float(input("Masukan jumlah detik: "))

jam = Masukan_Detik % 3600
sisa_waktu_jam = Masukan_Detik // 3600

Menit = jam % 60
sisa_waktu_Menit = jam // 60

sisa_waktu_detik = Menit

print()
print(f"Jam: {sisa_waktu_jam:.0f}")
print(f"Menit: {sisa_waktu_Menit:.0f}")
print(f"Detik: {sisa_waktu_detik:.0f}")
print()
print(f"Total waktu adalah: {sisa_waktu_jam:.0f} jam, {sisa_waktu_Menit:.0f} menit, {sisa_waktu_detik:.0f} detik")
print()

