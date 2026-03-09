kilometer = float(input("Masukan jarak(dalam satuan Kilo Meter):"))

meter = kilometer * 1000
centimeter = meter * 100
mil = kilometer * 0.621371

print()
print(f"Jarak: {meter:.0f} M")
print(f"Jarak: {centimeter:.0f} CM")
print(f"Jarak: {mil:.2f} Mil")
print()